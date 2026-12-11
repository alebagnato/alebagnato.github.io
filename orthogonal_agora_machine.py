"""
Orthogonal Maieutic Agora — Wonderful Agent State Machine
Reference implementation for local LM Studio (zero external dependencies).

Architecture:
- Region A (Workers): Dioxygen (O2, closed-book summarizer) & Dinitrogen (N2, title & alignment peer)
- Region B (Guardian): Socrates (maieutic mentor) + Deterministic Lexical & Bounds Guard
- [else] Distress Plan B: Formal non-hallucinatory exit path on doubts, faults, or non-convergence
"""

import difflib
import json
import urllib.request
from enum import Enum, auto
from pathlib import Path

LM_STUDIO_URL = "http://localhost:1234/v1/chat/completions"
MODEL_NAME = "google/gemma-4-e4b"

INCOMING_DIR = Path("./incoming").resolve()
OUT_DIR = Path("./out_agora").resolve()


class AgoraState(Enum):
    READY = auto()
    READING_FILE = auto()
    DEBATING = auto()
    MAIEUTIC_GUIDANCE = auto()
    RECONCILING = auto()
    COMPLETED = auto()
    DISTRESS_PLAN_B = auto()


def ask_lm_studio(system_prompt: str, user_prompt: str, schema: dict) -> dict:
    payload = {
        "model": MODEL_NAME,
        "temperature": 0.0,
        "max_tokens": 350,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "response_format": {
            "type": "json_schema",
            "json_schema": {"name": "agora_step", "strict": True, "schema": schema},
        },
    }
    req = urllib.request.Request(
        LM_STUDIO_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=300) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        return json.loads(data["choices"][0]["message"]["content"])


O2_SCHEMA = {
    "type": "object",
    "properties": {
        "summary": {"type": "string"},
        "has_doubts": {"type": "boolean"},
        "doubt_reason": {"type": "string"},
    },
    "required": ["summary", "has_doubts", "doubt_reason"],
    "additionalProperties": False,
}

N2_SCHEMA = {
    "type": "object",
    "properties": {
        "title": {"type": "string"},
        "aligned_with_o2": {"type": "boolean"},
        "peer_note": {"type": "string"},
    },
    "required": ["title", "aligned_with_o2", "peer_note"],
    "additionalProperties": False,
}

SOCRATES_SCHEMA = {
    "type": "object",
    "properties": {
        "approved": {"type": "boolean"},
        "guidance_for_o2": {"type": "string"},
        "guidance_for_n2": {"type": "string"},
    },
    "required": ["approved", "guidance_for_o2", "guidance_for_n2"],
    "additionalProperties": False,
}


def deterministic_guard(source: str, summary: str, title: str) -> tuple[bool, str]:
    if len(summary.split()) > 25:
        return False, f"O2 summary exceeds 25 words ({len(summary.split())})."
    if len(title.split()) > 10:
        return False, f"N2 title exceeds 10 words ({len(title.split())})."

    #src_names = {w.strip(".,;:!?\"'()") for w in source.split() if w[:1].isupper()}
    #out_names = {w.strip(".,;:!?\"'()") for w in (summary + " " + title).split() if w[:1].isupper()}

    # Only check capitalized words longer than 3 chars to skip sentence-initial stopwords ('The' vs 'Then', 'And', etc.)
    src_names = {w.strip(".,;:!?\"'()") for w in source.split() if len(w.strip(".,;:!?\"'()")) > 3 and w[:1].isupper()}
    out_names = {w.strip(".,;:!?\"'()") for w in (summary + " " + title).split() if len(w.strip(".,;:!?\"'()")) > 3 and w[:1].isupper()}

    for name in out_names - src_names:
        match = difflib.get_close_matches(name, src_names, n=1, cutoff=0.75)
        if match and abs(len(name) - len(match[0])) <= 1:
            return False, f"Proper noun spelling drift: '{name}' vs '{match[0]}'."
    return True, "OK"


class OrthogonalAgoraMachine:
    def __init__(self, max_rounds: int = 2):
        self.state = AgoraState.READY
        self.max_rounds = max_rounds
        self.log: list[str] = []

    def go(self, next_state: AgoraState, note: str) -> None:
        entry = f"{self.state.name} --> {next_state.name} | {note}"
        print(entry)
        self.log.append(entry)
        self.state = next_state

    def run(self, candidate_file: Path, out_dir: Path) -> None:
        out_dir.mkdir(parents=True, exist_ok=True)
        stem = candidate_file.stem

        # Principle 1: Deterministic Filesystem Sandbox
        resolved = candidate_file.resolve()
        if not resolved.is_relative_to(INCOMING_DIR) or not resolved.is_file():
            self.go(AgoraState.DISTRESS_PLAN_B, f"Sandbox boundary or missing file: {candidate_file}")
            return self._save_plan_b(out_dir, stem, "Sandbox boundary or missing file")

        self.go(AgoraState.READING_FILE, f"Reading {resolved.name}")

        # Principle 3: Explicit [else] Guard for Empty or Unreadable Files
        try:
            if resolved.stat().st_size == 0:
                self.go(AgoraState.DISTRESS_PLAN_B, "Empty file (0 bytes) detected via [else] guard")
                return self._save_plan_b(out_dir, stem, "Empty input file")
            source = resolved.read_text(encoding="utf-8").strip()
            if not source:
                self.go(AgoraState.DISTRESS_PLAN_B, "Whitespace-only file detected via [else] guard")
                return self._save_plan_b(out_dir, stem, "Blank input file")
        except Exception as e:
            self.go(AgoraState.DISTRESS_PLAN_B, f"File read exception: {e}")
            return self._save_plan_b(out_dir, stem, str(e))

        self.go(AgoraState.DEBATING, "Region A (O2 & N2) and Region B (Socrates) active")

        round_num = 0
        o2_feedback, n2_feedback = "", ""
        summary, title = "", ""

        while self.state not in (AgoraState.COMPLETED, AgoraState.DISTRESS_PLAN_B):
            if self.state in (AgoraState.DEBATING, AgoraState.RECONCILING):
                round_num += 1
                try:
                    o2 = ask_lm_studio(
                        "You are Dioxygen (O2). Write a closed-book summary (<=25 words) capturing the core ideas, "
                        "metaphors, and proper nouns of the source without adding outside facts. "
                        "Set has_doubts=true if the text is corrupted, incoherent, or too ambiguous.",
                        f"Source:\n{source}\n\n{o2_feedback}\n\n"
                        "IMPORTANT: Write summary in the exact same language as Source.",
                        O2_SCHEMA,
                    )
                    if o2["has_doubts"]:
                        self.go(AgoraState.DISTRESS_PLAN_B, f"O2 flagged doubt: {o2['doubt_reason']}")
                        return self._save_plan_b(out_dir, stem, o2["doubt_reason"])

                    summary = o2["summary"]

                    n2 = ask_lm_studio(
                        "You are Dinitrogen (N2), collaborating with O2. Propose a concise, evocative title (<=8 words) "
                        "that captures the central theme or metaphor of both the source text and O2's summary.",
                        f"Source:\n{source}\n\nO2 Summary:\n{summary}\n\n{n2_feedback}\n\n"
                        "IMPORTANT: Write title in the exact same language as Source.",
                        N2_SCHEMA,
                    )
                    title = n2["title"]
                    self.go(
                        AgoraState.MAIEUTIC_GUIDANCE,
                        f"Round {round_num} | O2: '{summary}' || N2: '{title}' (Peer note: {n2['peer_note']})",
                    )
                except Exception as e:
                    self.go(AgoraState.DISTRESS_PLAN_B, f"Worker runtime fault: {e}")
                    return self._save_plan_b(out_dir, stem, str(e))

            elif self.state == AgoraState.MAIEUTIC_GUIDANCE:
                code_ok, code_msg = deterministic_guard(source, summary, title)
                if not code_ok:
                    if round_num < self.max_rounds:
                        o2_feedback = f"Deterministic Guard: {code_msg}"
                        n2_feedback = f"Deterministic Guard: {code_msg}"
                        self.go(AgoraState.RECONCILING, f"Code guard triggered revision: {code_msg}")
                    else:
                        self.go(AgoraState.DISTRESS_PLAN_B, f"SocratesAlert (Code Guard): {code_msg}")
                        return self._save_plan_b(out_dir, stem, code_msg)
                    continue

                try:
                    socrates = ask_lm_studio(
                        "You are Socrates, a rigorous, domain-agnostic maieutic mentor. "
                        "Evaluate O2's summary (<=25 words) and N2's title (<=8 words) strictly against the source text. "
                        "Approve ONLY if: (1) zero outside facts or hallucinations appear, (2) O2 preserves the key roles, "
                        "claims, or metaphors of the source, and (3) N2's title captures the central theme without being overly generic. "
                        "Respect role limits: never ask N2 to cram full lists or every proper noun into an 8-word title. "
                        "If anything falls short on Round 1, set approved=false and give concise Socratic questions to O2 and N2. "
                        "If Round 2 has zero factual errors, zero hallucinations, and captures the main point, you MUST set approved=true—"
                        "do not reject for minor stylistic preferences.",
                        f"Round {round_num} of {self.max_rounds}\nSource:\n{source}\n\n"
                        f"O2 Summary:\n{summary}\nN2 Title:\n{title}\n\n"
                        "IMPORTANT: Reject if Summary or Title is not in the exact same language as Source.",
                        SOCRATES_SCHEMA,
                    )
                except Exception as e:
                    self.go(AgoraState.DISTRESS_PLAN_B, f"Socrates runtime fault: {e}")
                    return self._save_plan_b(out_dir, stem, str(e))

                if socrates["approved"]:
                    self.go(AgoraState.COMPLETED, f"Socrates approved on Round {round_num}!")
                elif round_num < self.max_rounds:
                    o2_feedback = f"Socrates to O2: {socrates['guidance_for_o2']}"
                    n2_feedback = f"Socrates to N2: {socrates['guidance_for_n2']}"
                    self.go(
                        AgoraState.RECONCILING,
                        f"Socrates mentors -> [O2: {socrates['guidance_for_o2']}] | [N2: {socrates['guidance_for_n2']}]",
                    )
                else:
                    self.go(AgoraState.DISTRESS_PLAN_B, "SocratesAlert: Max rounds reached without convergence")
                    return self._save_plan_b(
                        out_dir,
                        stem,
                        f"O2: {socrates['guidance_for_o2']} | N2: {socrates['guidance_for_n2']}",
                    )

        (out_dir / f"{stem}_newsfromagent13.json").write_text(
            json.dumps({"source_file": resolved.name, "title": title, "summary": summary}, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
        (out_dir / f"{stem}_governance.log").write_text("\n".join(self.log), encoding="utf-8")

    def _save_plan_b(self, out_dir: Path, stem: str, reason: str) -> None:
        payload = {"status": "DISTRESS_PLAN_B", "source_file": stem, "reason": reason, "trace": self.log}
        (out_dir / f"{stem}_detressebesoindaide.json").write_text(
            json.dumps(payload, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
        (out_dir / f"{stem}_governance.log").write_text("\n".join(self.log), encoding="utf-8")


if __name__ == "__main__":
    INCOMING_DIR.mkdir(parents=True, exist_ok=True)
    incoming_files = [
        p for p in sorted(INCOMING_DIR.iterdir())
        if p.is_file()
        and not p.name.startswith(".")
        and p.suffix.lower() in {"", ".txt", ".md"}
    ]

    if not incoming_files:
        print(f"Place any text files (.txt, .md, or extensionless) inside '{INCOMING_DIR}' and run again.")
    else:
        for file_path in incoming_files:
            print(f"\n=== Processing: {file_path.name} ===")
            OrthogonalAgoraMachine().run(file_path, OUT_DIR)
