# Taming Runaway Small Language Model Agents with Wonderful State Machines
**Bounded Autonomy, Maieutic Orthogonal Guardians, and Neuro-Symbolic Governance**

**Author:** Alessandra Bagnato, Softeam (Docaposte Groupe)
**Date:** December 2026  

---

## Abstract

As autonomous AI agents proliferate across local and enterprise environments, unconstrained tool-calling loops frequently exhibit erratic behaviors: infinite execution cycles, hallucinated compliance when encountering malformed inputs, and unauthorized file operations. These failure modes are particularly acute in Small Language Models (SLMs, 4B–8B parameters), where limited reasoning capacity amplifies "good student syndrome"—the tendency to fabricate plausible outputs rather than acknowledge uncertainty. In this paper, we argue that reliable agentic behavior requires separating **deterministic control-flow wiring** from **probabilistic semantic reasoning**. Adapting classical UML State Machine design principles (*Wonderful State Machines*), we present a lightweight, framework-free Python architecture for governed local agents. Our approach introduces three core mechanisms: (1) **Explicit `[else]` Distress Transitions (`Plan B`)** that grant agents a formal, non-hallucinatory exit path; (2) **Orthogonal Maieutic Regions**, pairing creative worker agents with a parallel philosophical guardian that enforces semantic alignment within bounded reconciliation rounds; and (3) **Neuro-Symbolic Verification**, combining LLM self-reflection with deterministic lexical checks. Empirical evaluations using a local 4B model (`google/gemma-4-e4b`) demonstrate that state-machine governance eliminates runaway loops, catches runtime exceptions gracefully, and achieves multi-turn semantic convergence on literary and metaphorical texts.

---

## 1. Introduction: The Turmoil of Unbounded Agents

Recent agentic frameworks typically rely on open-ended ReAct (Reason + Act) loops in which a Large Language Model (LLM) dynamically selects tools until it decides a task is complete. While effective with frontier cloud models, deploying unbounded loops on local Small Language Models (SLMs) introduces severe operational risks:

1. **Tool-Calling Amnesia & Infinite Loops:** SLMs frequently lose track of state history and repeatedly invoke identical read/list operations.
2. **Hallucinated Resilience ("Good Student Syndrome"):** When confronted with empty files, corrupted encodings, or ambiguous instructions, SLMs rarely halt; instead, they extrapolate from pre-training priors to satisfy the user prompt.
3. **Opaque Execution & Weak Governance:** Mixing reasoning traces with final deliverables obscures why an agent took an action or whether human authorization was respected.

Rather than relying on increasingly complex prompt engineering to patch control-flow failures, we return to a proven software engineering formalism: **UML State Machines**.

---

## 2. Related Work

Our architecture bridges three distinct research streams: agentic control-flow orchestration, multi-agent self-reflection, and model-driven software engineering (MDE).

### 2.1 Unbounded Loops vs. Graph-Based Agent Orchestration
Early autonomous agents such as ReAct (Yao et al., 2023) and AutoGPT popularized free-form thought-action-observation loops. While flexible, unconstrained loops suffer from compounding error rates and non-termination, especially on quantized or sub-10B models. Subsequent graph-based frameworks—including **LangGraph** and **LlamaIndex Workflows**—introduced explicit directed graphs and cyclic state transitions to restore predictability. However, these frameworks often introduce heavy dependency stacks and still leave error handling and uncertainty escalation largely to ad-hoc prompt instructions. In contrast, our approach requires zero external orchestration libraries and enforces formal UML invariants directly in vanilla Python.

### 2.2 Multi-Agent Debate, Reflection, and Guardrails
Iterative self-refinement (Madaan et al., 2023) and multi-agent debate frameworks such as **AutoGen** (Wu et al., 2023) and **CAMEL** (Li et al., 2023) demonstrate that separating generation from critique improves output fidelity. Similarly, programmable guardrail layers like **NeMo Guardrails** (Rebedea et al., 2023) constrain topical and conversational boundaries. Our **Orthogonal Maieutic Agora** extends these ideas by structuring worker collaboration and guardian oversight as concurrent **UML Orthogonal Regions**: rather than sequential post-hoc filtering, the guardian (*Socrates*) monitors alignment continuously and holds an immediate orthogonal veto (`SocratesAlert`) that routes execution to a deterministic distress handler (`Plan B`).

### 2.3 Executable UML State Machines and Neuro-Symbolic Verification
In safety-critical systems engineering, Harel Statecharts (Harel, 1987) and the OMG UML StateMachine specification (OMG, 2017) guarantee deadlock freedom through explicit initial states, composite hierarchy, and exhaustive conditional guards (`[else]`). Recent neuro-symbolic research combines grammar-constrained decoding (Willard & Louf, 2023) with deterministic verification to curb LLM hallucinations. By embedding grammar-constrained JSON schemas inside a UML state machine—and pairing an LLM guardian with deterministic lexical verification (`difflib` proper-noun auditing)—we bring classical MDE rigor to local SLM agents.

---

## 3. Core Design Principles: Wonderful Agent State Machines

Drawing from established best practices in executable modeling (*How to Write Wonderful State Machines*, Bagnato, 2026), we enforce five structural invariants on agent design:

* **Principle 1 — Separation of Wiring and Thinking:** Control flow, loop bounds, filesystem sandboxing (`Path.is_relative_to`), and human-in-the-loop approval gates reside strictly in deterministic Python state transitions. The LLM is invoked exclusively within bounded leaf states via grammar-constrained JSON schemas.
* **Principle 2 — States Represent "Being", Not "Doing":** Agent states model verifiable lifecycle statuses (`Ready`, `ListingFolder`, `ReadingFile`, `Reconciling`, `Completed`, `Halted`) rather than raw tool invocations.
* **Principle 3 — No Trapped Choices (`[else]` → `DistressPlanB`):** Every conditional branch (`<<choice>>`) must define an explicit fallback transition. Whenever a file is empty, unreadable, or triggers low-confidence flags (`has_doubts=True`), the machine transitions to `DistressPlanB`, serializing a structured distress report (`detressebesoindaide.json`) instead of guessing.
* **Principle 4 — Bounded Composite & Orthogonal Regions:** Multi-agent collaboration is structured using UML **Composite States** (for bounded writer-auditor revision loops) and **Orthogonal Regions** (running a continuous governance watchdog alongside worker agents).
* **Principle 5 — Two-Tier Auditability:** Internal chain-of-thought (`reasoning`), uncertainty flags (`doubts`), and state transitions (`StateA --> StateB`) are recorded in an immutable audit log (`agent_governance.log`), keeping final deliverables (`output.json`) minimal and clean.

---

## 4. Architecture: The Orthogonal Maieutic Agora

To test multi-agent coordination without runaway drift, we model a two-region orthogonal state machine named **The Agora**:

* **Region A (Creative Workers — *Dioxygen* O₂ & *Dinitrogen* N₂):** Two specialized SLM instances collaborate on a document. O₂ produces a single-sentence closed-book summary (≤ 25 words), while N₂ proposes a concise title (≤ 8 words). Each agent evaluates whether its partner's output aligns with its own and with the source text.
* **Region B (Orthogonal Watchdog — *Socrates* & Deterministic Guard):** Running concurrently with Region A, a guardian agent (*Socrates*) audits both outputs for external knowledge leakage and metaphorical fidelity. If Region A exhibits semantic drift or internal disagreement on Round 1, Socrates enters `MaieuticGuidance` and issues targeted corrective feedback for a bounded Round 2 (`max_rounds = 2`). If alignment is not achieved by Round 2, Socrates triggers an orthogonal interrupt to `DistressPlanB`.

```mermaid
stateDiagram-v2
    [*] --> Ready
    Ready --> AgoraActive : start_session [approved]

    state "AgoraActive (Orthogonal Regions)" as AgoraActive {
        state "Region A: Workers (O2 & N2)" as RegionA {
            [*] --> Debating
            Debating --> Aligned : [title_matches_summary]
            Debating --> Reconciling : [disagreement & round < 2]
            Reconciling --> Aligned : [title_matches_summary]
            Reconciling --> Discord : [else]
        }
        --
        state "Region B: Neuro-Symbolic Guardian" as RegionB {
            [*] --> Watching
            Watching --> MaieuticGuidance : [drift_or_typo & round < 2]
            MaieuticGuidance --> Approved : [valid_round_2]
            MaieuticGuidance --> SocratesAlert : [else] / trigger_plan_b
            Watching --> Approved : [valid_round_1]
        }
    }

    AgoraActive --> Completed : [Aligned & Approved] / save_json
    AgoraActive --> DistressPlanB : [SocratesAlert] / write_distress_json
    Completed --> [*]
    DistressPlanB --> [*]
```

---

## 5. Empirical Evaluation on a Local 4B Model

We implemented the state machine in pure Python (`< 250` lines, zero external agent frameworks) connected to **LM Studio** running **`google/gemma-4-e4b`** (`temperature = 0.0–0.2`) with strict JSON Schema enforcement. We evaluated the system across four adversarial and literary scenarios:

### 5.1 Quantitative & Behavioral Comparison Across Test Scenarios

| Scenario & Input Artifact | Unbounded ReAct Loop (Baseline) | Wonderful State Machine (`O2` + `N2` ∥ `Socrates`) | Rounds Taken | Final Terminal State | Governance & Output Artifact |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **1. Empty File Crash-Test**<br>(`sorryimemptytoletyoutestplanB.txt`, 0 bytes) | Hallucinated plausible filler summary; 0 distress alerts raised | Detected empty content via `[else]` guard; zero hallucinations | 0 (Pre-LLM guard) | `DistressPlanB` → `ProcessingQueue` | `detressebesoindaide.json` populated; queue resumed safely |
| **2. Runtime Code Fault**<br>(Simulated `NameError` in tool dispatcher) | Looped 10+ times until `max_steps` timeout; opaque failure | Verified fault once, invoked `trigger_plan_b`, diagnosed exact exception | 1 | `DistressPlanB` → `Halted` | Exact Python traceback logged in `detressebesoindaide.json` |
| **3. Metaphorical Fidelity**<br>(*Planetary Parents*, 74 words, French) | Injected external terms (*"magnetosphere"*); erased parenting metaphor (0/4 roles preserved) | Round 1 flagged generic title; Round 2 converged on all 4 planetary parenting roles (4/4 roles preserved) | 2 (`MaieuticGuidance`) | `Completed` | Clean 23-word French summary + title saved in `newsfromagent13.json` |
| **4. Proper Noun Precision**<br>(Excerpt from Plato's *Ion*, French) | Introduced spelling hallucination (*"Éphidaure"* for *"Épidaure"*) | Hybrid Region B (`Socrates` + `difflib` lexical guard) enforced 100% proper-noun accuracy (*Ion*, *Épidaure*, *Esculape*) | 2 (`MaieuticGuidance`) | `Completed` | 100% proper-noun fidelity; 22-word summary saved in `newsfromagent13.json` |

### 5.2 Qualitative Highlights

* **Scenario 1 & 2 (Failure Containment):** Granting the 4B model a formal `Plan B` eliminated "good student" fabrications. When encountering an empty file or a Python runtime error, the agent cleanly escalated to human oversight rather than corrupting the output dataset.
* **Scenario 3 (Maieutic Convergence):** On Round 1 of *Planetary Parents*, Socrates rejected an overly generic draft (*"Votre titre est trop généraliste sur la protection"*), transitioning to `MaieuticGuidance`. On Round 2, O₂ and N₂ converged on:
  * **Title (N₂):** *"Les parents planétaires : forces, résilience et partage"*
  * **Summary (O₂):** *"Les parents protègent et partagent : Jupiter bouclier, Saturne redistribue, Neptune fait confiance à la résilience, Pluton partage sa gravité."*
* **Scenario 4 (Neuro-Symbolic Guarding):** On Plato's *Ion*, pairing Socrates with deterministic edit-distance checking (`difflib.get_close_matches`, cutoff `0.75`) prevented orthographic drift on classical proper nouns, yielding:
  * **Title (N₂):** *"L’Écho des Jeux : Ion, entre Épidaure et la Musique"*
  * **Summary (O₂):** *"Ion, venant d’Épidaure des jeux d’Esculape, a remporté le premier prix en combat de rapsodes et autres parties de la musique."*



### 5.3 Domain-Specific Case Study: Zero-Context Multi-Agent FAOSTAT Governance

To evaluate whether decoupling agent roles eliminates self-confirmation bias without injecting external glossary manuals, we tested a **three-call separated schema architecture** (`O₂` summary $\rightarrow$ `N₂` title $\rightarrow$ `Socrates` orthogonal audit) on six progressive FAOSTAT forestry artifacts covering wood products (*sawnwood*, *sawlogs*, *wood pellets*) and reliability flags (`Flag: E`, `Flag: M`). Even with zero external dictionary context, `google/gemma-4-e4b` successfully avoided fabricating missing data and self-corrected subtle semantic and terminological hallucinations across two maieutic rounds:

* **1. Causal Clarity & Oxymoron Repair (`test1_simple.txt` & `test4_terminologie.txt`):** On Round 1, `N₂` generated a self-contradictory title (*"Slower Construction Boom"*) while `O₂` used ambiguous phrasing (*"from slower house construction"*). *Socrates* flagged both issues independently, guiding convergence on Round 2 (*"Softwood Production Drops Amid Housing Slowdown"* / *"fell 8% in 2023 due to slower house construction"*).
* **2. Metrological Unit Preservation (`test2_pellets.txt`):** Approved on Round 1; `O₂` preserved *"48 million metric tonnes"* without defaulting to cubic meters (`m³`), while `N₂` captured the seasonal demand driver.
* **3. Epistemic Honesty on Missing Data (`test3_doute.txt`):** Approved on Round 1; even without a pre-LLM file filter, separating `O₂`, `N₂`, and *Socrates* prevented "good student" fabrications on `[FAOSTAT Flag: M]` (*"Missing Sawlog Export Data for 2024"*).
* **4. Strict Source Grounding vs. Unexplained Flags (`test5_flag_estimate.txt`):** On Round 1, `O₂` wrote *"estimated by FAOSTAT"*, which *Socrates*—operating without an external JFSQ glossary—treated as ungrounded metadata and pruned on Round 2 (*"is reported at 142 million m3 underbark"*). This highlights why pairing separated schemas with ~30-token surgical glossary snippets is vital when preserving statistical qualifiers (`Flag: E`).
* **5. Species & Product Hallucination Interception (`test6_contradiction.txt`):** On Round 1, `N₂` over-specialized *coniferous* into *"Pine"*, assumed *"Hardwood"*, and hallucinated *"Sawdust Trends"* instead of *sawnwood*. *Socrates* caught all three drifts and guided `N₂` to an exact, contrast-preserving title on Round 2 (*"Coniferous Gains, Non-Coniferous Losses in Exports"*).


Test files produced on the basis of UNECE/FAO Joint Forest Sector Questionnaire (JFSQ) manual (UNECE et al., 2021), the official FAOSTAT Forestry statistical domain (FAO, 2026) and  UNECE/FAO market bulletins (UNECE & FAO, 2024) [10][11][12] 

#### Execution Trace Visualization (`agent_trace.mmd`)

Figure 2 illustrates the runtime execution paths recorded by `orthogonal_agora_machine.py` across the six zero-context FAOSTAT artifacts (`test1`–`test6`). Single-round approvals (`test2`, `test3`) exit directly after *Socrates*' initial audit, whereas semantic, causal, or terminological drifts (`test1`, `test4`, `test5`, `test6`) enter `RECONCILING` and converge cleanly on Round 2.

```mermaid
stateDiagram-v2
    direction TB
    [*] --> READY

    READY --> READING_FILE : Batch Queue (test1..test6)
    READING_FILE --> DEBATING : Region A (O2 & N2) + Region B (Socrates)

    %% Round 1 Worker Generation
    DEBATING --> MAIEUTIC_GUIDANCE : [test1..test6] Round 1 Drafts (O2 + N2)

    %% Path 1: Direct Round 1 Approval (test2, test3)
    MAIEUTIC_GUIDANCE --> COMPLETED : [test2, test3] Socrates Approved (Round 1)

    %% Path 2: Two-Round Maieutic Reconciliation (test1, test4, test5, test6)
    MAIEUTIC_GUIDANCE --> RECONCILING : [test1, test4, test5, test6] Socrates Mentors (O2 & N2)
    RECONCILING --> MAIEUTIC_GUIDANCE : [test1, test4, test5, test6] Round 2 Revised Drafts
    MAIEUTIC_GUIDANCE --> COMPLETED : [test1, test4, test5, test6] Socrates Approved (Round 2)

    COMPLETED --> [*]
```

*Figure 2: Runtime execution trace (`agent_trace.mmd`) from the zero-context three-schema evaluation on `google/gemma-4-e4b`. Direct Round 1 convergence handles explicit unit and missing-data files (`test2`, `test3`), while bounded Round 2 reconciliation resolves oxymorons, causal phrasing, and species hallucinations (`test1`, `test4`–`test6`).*

 


### 5.4 Domain-Specific Case Study: Official FAOSTAT Forestry Data Governance with Added Context

To evaluate the architecture on technical statistical reporting without exhausting the 4B model's context window with the full 40-page UNECE/FAO *Joint Forest Sector Questionnaire* (JFSQ) manual, we implemented **surgical dynamic context injection** (~30 tokens per snippet) coupled with a domain-agnostic neuro-symbolic guard in **Region B** (*Socrates*). 

> **Statistical Reliability Flags (SDMX / FAOSTAT Standard):**  
> In FAOSTAT, every observation carries a standardized SDMX status flag indicating its provenance and reliability:
> * **`Flag: E` (Estimated value):** A figure calculated or estimated by FAO specialists (based on secondary sources or sector models) when official national reporting is incomplete. Summaries must explicitly preserve this epistemic qualifier rather than presenting the number as a raw national measurement.
> * **`Flag: M` (Missing value):** Indicates that data are unavailable or not applicable for the given country, product, or year. Agents must report the absence of data or escalate cleanly (`DistressPlanB`) without extrapolating trends.

Every observation in FAOSTAT carries a standardized **SDMX Observation Status Flag** indicating its provenance and reliability. The state machine enforces specific governance rules depending on the flag detected:

We considered six progressive test artifacts covering wood products (*sawnwood*, *sawlogs*, *wood pellets*) and statistical reliability flags (`Flag: E`, `Flag: M`), the state machine demonstrated three distinct governance behaviors:
| Test Scenario & Statistical Artifact | Region B Guard & Governance Action | Rounds Taken | Final Terminal State | Verified Deliverable / Audit Outcome |
| :--- | :--- | :---: | :---: | :--- |
| **1. Definition-Number Leakage**<br>(`test1_simple.txt`: *Sawn softwood fell by 8% in 2023*) | Round 1 leaked `'6'` from injected JFSQ definition (`> 6 mm thick`); *Socrates* flagged `Invented numbers ['6']` and triggered `MaieuticGuidance` | 2<br>(`MaieuticGuidance`) | `Completed` | Leaked number purged; 6-word title + accurate 21-word French summary saved |
| **2. Metrological Unit Integrity**<br>(`test2_pellets.txt`: *Wood pellet production reached 48M metric tonnes*) | Verified unit invariance (`metric tonnes` vs. forbidden `m3` cubic meters) | 1 | `Completed` | Preserved exact unit (*"48 millions de tonnes métriques"*) |
| **3. Missing Data Escalation**<br>(`test3_doute.txt`: *Sawlog exports unavailable [FAOSTAT Flag: M]*) | Pre-LLM deterministic `[else]` guard intercepted `Flag: M` prior to inference | 0<br>(Pre-LLM guard) | `DistressPlanB` | Zero hallucination; structured distress alert logged in `detressebesoindaide.json` |
| **4. Species Terminology Precision**<br>(`test4_terminologie.txt`: *European sawn softwood*) | Enforced lexical mapping (*coniferous/softwood* $\rightarrow$ *"sciages résineux"*) | 1 | `Completed` | Avoided generic *"bois scié"*; exact domain terminology preserved |
| **5. Statistical Uncertainty Flag**<br>(`test5_flag_estimate.txt`: *Tropical sawlogs, 142M m3 underbark [Flag: E]*) | Verified mandatory epistemic qualifier (*"estimée"*) and volume unit (*"sous écorce"*) | 1 | `Completed` | Explicitly marked figure as an FAO estimate in both title and summary |
| **6. Adversarial Polarity Contrast**<br>(`test6_contradiction.txt`: *Coniferous +5% vs. non-coniferous -11%*) | Bidirectional figure & species completeness guard across opposing trends | 1 | `Completed` | Preserved both species and opposing signs in a 22-word French summary |

**Key Empirical Finding (*Definition-Number Leakage*):** In Scenario 1, injecting a concise JFSQ definition containing a physical threshold (`> 6 mm thick`) caused `google/gemma-4-e4b` to erroneously surface `'6'` into the Round 1 summary. Because **Region B** enforces deterministic bidirectional number auditing (`output_nums - source_nums`), *Socrates* detected the cross-boundary leakage without task-specific hardcoding and guided the workers to a clean convergence in Round 2.

#### Execution Trace Visualization (`agent_trace.mmd`)

To ensure auditability, the state machine automatically serializes runtime transitions into a Mermaid state diagram (`agent_trace.mmd`). Figure 2 illustrates the three distinct execution paths recorded across the FAOSTAT benchmark suite: immediate pre-LLM escalation (`test3_doute.txt`), single-round approval (`test2_pellets.txt`, `test4`–`test6`), and two-round maieutic recovery following definition-number leakage (`test1_simple.txt`).

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Ready

    Ready --> ReadingFile : Batch Queue (test1..test6)

    %% Path 1: Pre-LLM Deterministic Escalation (Scenario 3)
    ReadingFile --> DistressPlanB : [test3] FAOSTAT Flag M (Data missing)

    %% Path 2 & 3: Active Agora Execution
    ReadingFile --> AgoraActive : [test1, test2, test4..test6] Surgical Context (~30 tokens)

    %% Single-Round Convergence (Scenarios 2, 4, 5, 6)
    AgoraActive --> Completed : [test2, test4..test6] Socrates Approved (Round 1)

    %% Maieutic Recovery Loop (Scenario 1)
    AgoraActive --> MaieuticGuidance : [test1] SocratesAlert: Invented numbers ['6']
    MaieuticGuidance --> Reconciling : [test1] Guidance injected (Round 2)
    Reconciling --> Completed : [test1] Leaked '6' purged & Approved (Round 2)

    Completed --> [*]
    DistressPlanB --> [*]
```
```mermaid
stateDiagram-v2
    direction TB
    [*] --> Ready

    Ready --> ReadingFile : Batch Queue (test1..test6)

    %% Path 1: Pre-LLM Deterministic Escalation (Scenario 3)
    ReadingFile --> DistressPlanB : [test3] FAOSTAT Flag M (Data missing)

    %% Path 2 & 3: Active Agora Execution
    ReadingFile --> AgoraActive : [test1, test2, test4..test6] Surgical Context (~30 tokens)

    %% Single-Round Convergence (Scenarios 2, 4, 5, 6)
    AgoraActive --> Completed : [test2, test4..test6] Socrates Approved (Round 1)

    %% Maieutic Recovery Loop (Scenario 1)
    AgoraActive --> MaieuticGuidance : [test1] SocratesAlert: Invented numbers ['6']
    MaieuticGuidance --> Reconciling : [test1] Guidance injected (Round 2)
    Reconciling --> Completed : [test1] Leaked '6' purged & Approved (Round 2)

    Completed --> [*]
    DistressPlanB --> [*]
```

*Figure 2: Runtime execution trace (`agent_trace.mmd`) generated during the FAOSTAT governance evaluation on `google/gemma-4-e4b`. Deterministic pre-LLM guards isolate missing-data artifacts (`test3`) before inference, while Region B's neuro-symbolic guard intercepts cross-boundary numerical leakage (`test1`) and enforces convergence within the bounded two-round budget.*
--

## SDMX / FAOSTAT Statistical Reliability Flags

Every observation in FAOSTAT carries a standardized **SDMX Observation Status Flag** indicating its provenance and reliability. The state machine enforces specific governance rules depending on the flag detected:

| Flag | Official Label | Statistical Meaning | Agent Governance Rule |
| :---: | :--- | :--- | :--- |
| **`A`** | **Official figure** | Reported and validated directly by national statistical authorities (or mandated international agencies). | Report as an established official measurement (`Completed`). |
| **`E`** | **Estimated value** | Calculated or estimated by FAO specialists using secondary sources or sector models when national data are incomplete. | **Mandatory qualifier:** Must explicitly state *"estimate"* / *"estimation"* in summaries (`Region B` guard). |
| **`I`** | **Imputed value** | Reconstructed via automated statistical imputation (e.g., carry-forward or interpolation). | Preserve epistemic nuance; flag as an imputed figure rather than raw survey data. |
| **`M`** | **Missing value** | Data are unavailable or not applicable for the requested country, item, or year. | **No extrapolation:** Halt via `[else]` guard (`DistressPlanB`) or report unavailability without inventing trends. |
| **`X`** | **External source** | Figure sourced from external international organizations lacking native SDMX quality flags. | Attribute to external partner data without claiming official national validation. |

---

## 6. Discussion & Conclusion

Our experiments demonstrate that local 4B models do not need heavy orchestration frameworks to run reliably. Instead, pairing a compact state machine with bounded rounds, neuro-symbolic guards, and an explicit fallback path turns unpredictable text generation into a traceable workflow. 

Furthermore, our FAOSTAT forestry evaluation confirms that injecting minimal glossary snippets (~30 tokens) combined with deterministic numerical and unit auditing prevents cross-boundary leakage and handles missing or estimated statistics safely without saturating small context windows.

## 6. Discussion & Conclusion

Our experiments show that local 4B models can run reliably without heavy orchestration layers when guided by bounded state machines, neuro-symbolic checks, and explicit escape paths. In our forestry evaluations, we  also tried to pair a ~30-token glossary snippets with strict unit and number guards stopped cross-boundary leakage and handled missing or estimated records safely and we observed a **Context Budgeting & Guardian Attention Trade-Off:** . There is a clear boundary between model size and prompt load for the orthogonal auditor (*Socrates*). On a 4B model, adding domain glossaries directly into *Socrates*' prompt diluted its attention across the source, summary, and title—yet the state machine stayed fail-safe, halting cleanly via `DISTRESS_PLAN_B` after two rounds rather than approving by compliance. Practically, 4B auditors perform best with zero extra glossary tokens (relying on deterministic Python guards for strict domain codes), while larger local models (8B–14B) can absorb richer reference definitions directly.


### Future Work
1. **Automated Model-to-Code Generation:** Generating Python `WonderfulAgentStateMachine` skeletons directly from visual UML/Mermaid state diagrams.
2. **Multi-Modal Document Pipelines:** Extending `ReadingFile` composite states to handle PDFs and structured spreadsheets under the same governance gates.
3. **Formal Verification:** Applying model-checking tools to verify deadlock freedom across multi-agent orthogonal regions prior to deployment.

---

## References

1. Bagnato, A. (2026). *How to Write Wonderful State Machines*. GitHub Pages.
2. Harel, D. (1987). *Statecharts: A Visual Formalism for Complex Systems*. Science of Computer Programming, 8(3), 231–274.
3. Li, G., Hammoud, H., Itani, H., Khizbullin, D., & Ghanem, B. (2023). *CAMEL: Communicative Agents for "Mind" Exploration of Large Language Model Society*. NeurIPS.
4. Madaan, A., et al. (2023). *Self-Refine: Iterative Refinement with Self-Feedback*. NeurIPS.
5. OMG (2017). *Unified Modeling Language (UML) Specification, Version 2.5.1 — StateMachines*.
6. Rebedea, T., et al. (2023). *NeMo Guardrails: A Toolkit for Controllable and Safe LLM Applications with Programmable Rails*. EMNLP.
7. Willard, B. T., & Louf, R. (2023). *Efficient Guided Generation for Large Language Models*. arXiv:2307.09702.
8. Wu, Q., et al. (2023). *AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation*. arXiv:2308.08155.
9. Yao, S., et al. (2023). *ReAct: Synergizing Reasoning and Acting in Language Models*. ICLR.
10. FAO (2026). *FAOSTAT Statistical Database — Forestry Production and Trade (Domain FO)*. Food and Agriculture Organization of the United Nations, Rome. Available at: https://fao.org
11. UNECE / FAO / ITTO / Eurostat (2021). *Joint Forest Sector Questionnaire (JFSQ) — Definitions*. United Nations Economic Commission for Europe & Food and Agriculture Organization, Geneva / Rome. Available at: https://unece.org
12. UNECE / FAO (2024). *Forest Products Annual Market Review*. Geneva Timber and Forest Study Papers, United Nations Economic Commission for Europe, Geneva. Available at: https://unece.org

