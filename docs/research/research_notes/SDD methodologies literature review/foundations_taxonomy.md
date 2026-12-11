# Foundations, Taxonomy and Academic Literature of Spec-Driven Development (SDD) with AI Coding Agents

Research date: 2026-12-10. Source-status legend: **[PR]** = peer-reviewed (journal/conference/workshop proceedings); **[PP]** = preprint, no peer-review status shown; **[OP]** = practitioner opinion/analysis (blog, radar); **[BIB]** = classic reference cited from standard bibliographic knowledge, not re-fetched in this session (the writer should spot-check DOIs).

## Definitions and taxonomies of SDD

### Takeaway
The most widely adopted taxonomy is Böckeler's three levels: **spec-first, spec-anchored, spec-as-source** (Oct 2025). Academic preprints have taken it over directly. Thoughtworks placed SDD in "Assess" (Nov 2025) with cautions about elaborate workflows and hard-to-review specs. The first empirical practice study (Agarwal et al., 2026) confirms the main critiques: higher planning and review cost, and specs that decay.

### Cited Findings
- **Böckeler's definition and levels [OP]:** SDD means "writing a 'spec' before writing code with AI", and the spec becomes the source of truth for human and AI. — [Böckeler, "Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl", martinfowler.com, 15 Oct 2025](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
  - *Spec-first*: a well-considered spec is written first and used for the task at hand.
  - *Spec-anchored*: the spec is kept after the task and used to evolve and maintain the feature.
  - *Spec-as-source*: the spec is the main artifact over time; humans edit only the spec, never the code.
  - All tools she examined were spec-first, but not all aim higher. — [same](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- **Tool placement in Böckeler's taxonomy [OP]:**
  - Kiro (Requirements → Design → Tasks; "steering" memory-bank files) is mostly spec-first.
  - GitHub spec-kit (Constitution → Specify → Plan → Tasks; a branch per spec) is in practice spec-first, although GitHub aspires to spec-anchored.
  - Tessl is the only tool that explicitly aims for spec-anchored and explores spec-as-source. It maps one spec to one code file and marks generated code "do not edit". — [same](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- **Vendor definitions quoted by Böckeler:**
  - GitHub: "maintaining software means evolving specifications".
  - Tessl: "specs — not code — are the primary artifact".
  - Böckeler calls the term "semantically diffused"; it is sometimes used as a synonym for "detailed prompt". — [same](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- **Böckeler's critiques [OP]:**
  - Review burden: spec-kit produced many repetitive markdown files; she would "rather review code than all these markdown files".
  - One size doesn't fit all: Kiro turned a small bug into 4 user stories with 16 acceptance criteria, and spec-kit was overkill for a 3–5 point feature.
  - False sense of control: agents ignored specs (re-creating existing classes, duplicating code) or over-applied constitution rules.
  - Unclear separation between functional and technical content.
  - Unclear who writes the specs.
  - Parallel with model-driven development (MDD): spec-as-source risks "inflexibility *and* non-determinism". — [same](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- **Thoughtworks Technology Radar, Nov 2025 [OP]:**
  - "Spec-driven development" blip in the **Assess** ring, published 5 Nov 2025. It is not on the current edition.
  - Describes SDD as starting from a structured functional spec, broken into smaller pieces, solutions and tasks.
  - Names Kiro, spec-kit (with a "constitution" of immutable principles) and Tessl.
  - Cautions: workflows "remain elaborate and opinionated"; behaviour varies by task size and type; some tools generate lengthy spec files that are hard to review; generated PRDs and user stories have unclear intended users.
  - Suggests SDD may repeat the "bitter lesson" that hand-crafted rules for AI don't scale. — [Thoughtworks Radar: Spec-driven development](https://www.thoughtworks.com/radar/techniques/spec-driven-development)
- **Thoughtworks Radar, Apr 2026, GitHub Spec Kit blip [OP]:**
  - Teams fall into two camps: minimal structure with agents versus defined workflows with detailed specs.
  - Flags "instruction bloat".
  - Notes that experienced engineers tend to get the most value.
  - The search snippet did not show the ring. — [Thoughtworks Radar: GitHub Spec Kit](https://www.thoughtworks.com/radar/languages-and-frameworks/github-spec-kit)
- **Academic adoption of the taxonomy [PP]:**
  - Piskala (arXiv 2602.00180, Jan 2026; submitted to AIware 2026, acceptance not shown) defines SDD as treating the spec as source of truth, with code as a generated or verified secondary artifact.
  - Adopts the same three "levels of specification rigor" (spec-first / spec-anchored / spec-as-source).
  - Offers a decision framework for when SDD adds value.
  - Reports no quantitative results. — [arXiv:2602.00180](https://arxiv.org/abs/2602.00180)
- **Practice-based characterisation [PP]:** Agarwal, Singhal, Macvean, Vasilescu, Breaux, "Spec-Driven Development as Prescribed and as Practiced" (arXiv 2608.25202, Aug 2026, v5 Nov 2026). — [arXiv:2608.25202](https://arxiv.org/abs/2608.25202)
  - Data: Reddit thematic analysis, 21 practitioner interviews (8 tool makers), and 266 repositories drawn from **SpecMine**, a corpus of 470,795 spec files from 73,030 GitHub repositories.
  - Specs are meant to capture intent, but many contain implementation detail. That detail may help agents but makes specs prone to decay.
  - SDD is used selectively, mostly for new features.
  - Practitioners report more reliable agent behaviour, but higher planning and review costs.
  - Spec–code checks mostly happen when work is completed, not over time.
  - Individual benefit comes from clarifying intent before delegating; team benefit depends on SDD becoming a shared process.

### Inferences
- The Böckeler levels classify one dimension only: **spec lifetime and authority** (how long the spec lives and whether it or the code is the source of truth). They do not say how formal a spec is, who writes it, or how it is verified. A comparison matrix needs more axes (see next section).
- The critiques come together on four points: review burden, poor fit for small tasks, agents not obeying specs, and MDD-style rigidity. Agarwal et al. give the first independent (non-vendor) support for the review-cost and spec-decay critiques.
- Neither Böckeler nor the Thoughtworks blip explicitly says "waterfall"; that framing comes from wider commentary. The writer should attribute it carefully, or not at all, if no primary source is cited.

### Gaps
- No peer-reviewed taxonomy paper on SDD was found; all taxonomy work is either opinion or preprint.
- The Apr 2026 Spec Kit Radar ring was not confirmed.
- No primary source was found that makes the "waterfall returns" critique in rigorous form.

## Classification dimensions and a proposed comparison matrix

### Takeaway
The literature gives evidence for about 12 dimensions on which SDD methods differ. Spec lifetime (Böckeler levels) is only one. Formality and explicitness, traceability, human gates, and verification strategy are the dimensions with measured effects.

### Cited Findings
- **Spec lifetime and authority:** spec-first / spec-anchored / spec-as-source. — [Böckeler 2025](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- **Workflow stages differ by tool:**
  - Kiro: Requirements → Design → Tasks, with user stories and acceptance criteria.
  - spec-kit: Constitution → Specify → Plan → Tasks.
  - Tessl: spec per code file. — [Böckeler 2025](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- **Granularity and right-sizing:** tools over-specify small tasks (16 acceptance criteria for one bug). — [Böckeler 2025](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html); Thoughtworks notes behaviour varies with task size. — [Radar](https://www.thoughtworks.com/radar/techniques/spec-driven-development)
- **Formality and explicitness has a measured effect [PR per listing]:** Onagh & Nayebi, "How Specification Explicitness Shapes Failure in LLM-Generated Code" — [arXiv:2611.20195](https://arxiv.org/abs/2611.20195)
  - Design: controlled experiment, 72 participants, three explicitness levels.
  - Lightweight structure reduced hidden-test failures by only 8.7%.
  - Explicit behavioural obligations (constraints, invariants, negative requirements, edge cases, tie-breaking, exceptions) cut failures by **47.2%** and distinct failure modes by 20.5%.
  - Invariant violations fell 66.1%; unsupported assumptions fell 59.5%.
  - After a requirement change, explicit specs caused regressions in more submissions, but each affected submission lost less behaviour.
  - Without explicit obligations, participants overestimated correctness by about 23 percentage points.
  - Caveat: the listing says "accepted to ICSE 2026", but the arXiv v1 date is Nov 2026, so the venue claim should be verified.
- **Traceability mechanism (artifact-level vs per-line citations vs post-hoc trace maps) [PP]:** Panda, arXiv 2606.30689 — [arXiv:2606.30689](https://arxiv.org/abs/2606.30689)
  - Compared traceSDD (per-line requirement citations), Spec Kit (artifact-level) and OpenSpec (post-hoc trace maps).
  - Runs: 240 implementations on Claude Sonnet 4.6 and 600 on GLM-5-turbo.
  - Only the cited condition enabled automated hallucination detection: 86.4% and 88.0%, with 0% false positives (all other conditions 0%).
  - The cited condition was *less* deterministic than the uncited one (d = −0.76 and −0.72).
  - traceSDD was more deterministic than Spec Kit (d = 0.47, p = 0.049; d = 0.42, p = 0.003); no significant difference from OpenSpec.
- **Human gates and multi-agent roles [PP]:** Abdo & Brom, "A Gated Spec-Driven Workflow" (arXiv 2611.05094; authors' own projects) — [arXiv:2611.05094](https://arxiv.org/abs/2611.05094)
  - Workflow: user approval at every stage, a reviewer subagent with stage-specific defect lists, an executor allowed to edit only declared files, and orchestrator file-inventory checks.
  - Scope: 9 features across 7 projects.
  - 5 of 9 features completed all planned tasks; 288 of 581 planned tasks were completed block by block.
  - The executor stayed within its declared files. It left 1 undeclared change, which the inventory check caught.
  - The weak point is the orchestrator judging its own checks: 11 of 247 block checks recorded undeclared changes, and work halted only 4 times.
- **Who writes the spec, and functional vs technical content:** this is unresolved in tools. — [Böckeler 2025](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html). In practice, specs mix intent and implementation detail. — [Agarwal et al. 2026](https://arxiv.org/abs/2608.25202)
- **Greenfield vs brownfield:** SDD is used mostly for new features. — [Agarwal et al. 2026](https://arxiv.org/abs/2608.25202). Repository-scale change needs dependency-aware planning. — [CodePlan, arXiv:2309.12499](https://arxiv.org/abs/2309.12499)
- **Test strategy:** spec-driven test generation from pre- and post-conditions beat baseline tests in 77.8% of cases and human-written tests in 56.7%, using LLM-as-a-judge. This comes from a search snippet of arXiv 2608.17177 (slated for the SpecOps 2026 workshop); not verified on the full page. — [arXiv:2608.17177](https://arxiv.org/abs/2608.17177)
- **Persistent project context ("constitution", steering, AGENTS.md):** see the empirical section; evidence is mixed. — [Gloaguen et al.](https://arxiv.org/abs/2602.11988); [Lulla et al.](https://arxiv.org/abs/2601.20404)

### Proposed comparison matrix (rows = methods/tools; columns below)
| # | Dimension | Typical values |
|---|---|---|
| 1 | Spec lifetime / authority | spec-first · spec-anchored · spec-as-source |
| 2 | Artifact chain | e.g. constitution → requirements → design/plan → tasks → tests |
| 3 | Granularity | per change / per feature / per module / per file / whole system |
| 4 | Formality | free NL · structured NL (EARS, user story + acceptance criteria) · Gherkin · contracts (pre/post, invariants) · types/schemas (OpenAPI) · formal (TLA+, Dafny) |
| 5 | Explicitness of behavioural obligations | none · edge cases · invariants + negative requirements |
| 6 | Spec author | human · AI-drafted with human edits · AI only |
| 7 | Human gates | count and position (after requirements, plan, tasks, before merge) |
| 8 | Agent roles | single agent · planner/executor · + reviewer/verifier subagents |
| 9 | Verification / test strategy | none · tests derived from spec (TDD/ATDD) · spec–code trace checks · formal verification |
| 10 | Traceability | none · artifact-level · per-requirement IDs · per-line citations |
| 11 | Project context / memory | none · constitution · steering/rules files (AGENTS.md etc.) |
| 12 | Greenfield vs brownfield support | new projects only · reverse-engineers specs from existing code |
| 13 | Change management | new spec per change (delta) · edit living spec · regenerate code from spec |
| 14 | Tool coupling | method only · CLI scaffold · IDE-integrated |

### Inferences
- Dimensions 5, 7/8, 9 and 10 have the only measured effects so far. A matrix that leaves them out would miss what the evidence says matters.
- There is a visible trade-off: richer traceability (per-line citations) improves verifiability but lowers determinism (Panda 2026). Richer explicitness lowers failures but increases regressions after spec changes (Onagh & Nayebi).

### Gaps
- No study was found that compares tools across the full matrix. Values for specific tools (e.g. BMAD, OpenSpec, Kiro) must come from other researchers' tool notes.
- The arXiv 2608.17177 result was not verified beyond a search snippet.

## Historical roots and lessons from earlier waves

### Takeaway
SDD repackages ideas from five earlier traditions: requirements engineering, design by contract, BDD/ATDD/TDD, model-driven engineering, and literate programming. These waves succeeded where specs stayed **executable or checkable** (tests, contracts, types). They struggled where specs were **separate documents or models that drifted** from code, or that imposed rigid tooling (MDE). Böckeler explicitly flags the MDD parallel.

### Cited Findings
- **Requirements engineering:**
  - IEEE 830-1998 (SRS recommended practice) was superseded by ISO/IEC/IEEE 29148 (2011, revised 2018). The standard defines quality characteristics of good requirements: necessary, unambiguous, complete, consistent, verifiable, traceable, and so on. — [BIB] [ISO/IEC/IEEE 29148:2018](https://www.iso.org/standard/72089.html)
  - Onagh & Nayebi tie their explicitness results back to standards that stress explicit constraints and verifiable acceptance criteria. — [arXiv:2611.20195](https://arxiv.org/abs/2611.20195)
- **EARS (Easy Approach to Requirements Syntax):** Mavin et al., RE 2009. It defines five templates (ubiquitous, event-driven "When…", state-driven "While…", unwanted-behaviour "If…then", optional-feature "Where…") to reduce ambiguity in natural-language requirements. Kiro's requirements format uses EARS-style acceptance criteria. — [BIB] [Mavin et al., "EARS", RE'09, doi:10.1109/RE.2009.9](https://doi.org/10.1109/RE.2009.9)
- **Design by Contract:** Meyer, "Applying 'Design by Contract'", IEEE Computer 1992. Pre-conditions, post-conditions and invariants are checkable specs attached to code. — [BIB] [doi:10.1109/2.161279](https://doi.org/10.1109/2.161279). Modern echo: agents that write pre- and post-conditions first produce better tests. — [arXiv:2608.17177](https://arxiv.org/abs/2608.17177) [PP, snippet only]
- **TDD / BDD / ATDD / Specification by Example:**
  - Beck, *Test-Driven Development: By Example* (2002) — [BIB]
  - North, "Introducing BDD" (2006) — [BIB] [dannorth.net](https://dannorth.net/introducing-bdd/)
  - Adzic, *Specification by Example* (2011) — [BIB]
  - These make examples and tests the executable spec. Piskala's SDD survey places BDD frameworks as precursors of AI SDD toolkits. — [arXiv:2602.00180](https://arxiv.org/abs/2602.00180)
  - Mixed TDD evidence in humans: Fucci et al. (IEEE TSE 2017) found that short cycles (granularity), rather than test-first order, explained quality and productivity outcomes. — [BIB] [doi:10.1109/TSE.2016.2616877](https://doi.org/10.1109/TSE.2016.2616877)
- **Model-driven engineering (MDE/MDA):**
  - Industrial studies by Hutchinson, Whittle et al. found MDE succeeded mainly where it fitted organisational context and used domain-specific, narrow models. It struggled with tooling, rigidity and keeping models and code in sync. — [BIB] [Hutchinson et al., ICSE 2011, doi:10.1145/1985793.1985858](https://doi.org/10.1145/1985793.1985858); [Whittle, Hutchinson, Rouncefield, IEEE Software 2014, doi:10.1109/MS.2013.65](https://doi.org/10.1109/MS.2013.65)
  - Böckeler warns that spec-as-source may combine MDD's inflexibility with LLM non-determinism. — [martinfowler.com](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- **Literate programming:** Knuth (Computer Journal 1984). Prose explanation is primary and code is woven into it, which anticipates "spec as primary artifact". It saw little mainstream adoption outside notebooks. — [BIB] [doi:10.1093/comjnl/27.2.97](https://doi.org/10.1093/comjnl/27.2.97)
- **Waterfall:** Royce (1970) already argued for iteration and feedback; the "big up-front spec" reading is a misreading. — [BIB] Royce, "Managing the Development of Large Software Systems", Proc. IEEE WESCON 1970. Böckeler favours "small, iterative steps" over heavy up-front specs. — [martinfowler.com](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- **The "bitter lesson" caution:** hand-crafted rules for AI may not scale. — [Thoughtworks Radar](https://www.thoughtworks.com/radar/techniques/spec-driven-development)

### Inferences
- **Lesson 1, executable beats descriptive:** the durable successes (TDD, contracts, types, Gherkin) produced specs that machines check. SDD methods that compile specs into tests or trace checks are more likely to avoid drift.
- **Lesson 2, sync cost kills separate artifacts:** MDE and big SRS documents suffered when models drifted from code. Spec-anchored and spec-as-source SDD inherit exactly this risk. Agarwal et al. already observe spec decay and completion-time-only checks.
- **Lesson 3, granularity and iteration matter more than ordering:** this holds in TDD research (Fucci) and in Böckeler's preference for small steps. The lesson for SDD is to right-size specs per change.
- **Lesson 4, what is new:** LLMs lower the cost of writing specs (they can be AI-drafted) and of translating spec to code. The cost of reading and reviewing them does not fall. This moves the bottleneck to human review, matching the review-burden critique.

### Gaps
- Classic references marked [BIB] were not re-fetched this session. DOIs should be spot-checked.
- No empirical study was found that compares EARS vs Gherkin vs free-form NL specs as inputs to coding agents.

## Empirical literature (2023–2026) on specs, planning and context for LLM coding agents

### Takeaway
Evidence consistently shows that **explicit requirements, tests in the prompt, and planning** improve LLM code correctness on benchmarks and in controlled experiments. Evidence on **repository context files** (AGENTS.md / CLAUDE.md) is mixed: they bring efficiency gains in one study, slight harm or no effect on correctness in others. Productivity evidence for real developers is sobering (METR: 19% slower). Direct evaluations of SDD tools are few, small and all preprints.

### Cited Findings
**Planning-based generation**
- **Self-planning [PR]:** Jiang et al., TOSEM 33(7), 2024 (journal-first at ASE 2024).
  - Method: a plan phase, then implementation guided by the plan.
  - Up to **25.4% relative Pass@1 improvement** over direct generation and up to 11.9% over chain-of-thought. — [arXiv:2303.06689](https://arxiv.org/abs/2303.06689); [ASE 2024 listing](https://conf.researchr.org/details/ase-2024/ase-2024-journal-first-papers/25/Self-planning-Code-Generation-with-Large-Language-Models)
- **CodePlan:** Bairi et al. frame repository-level coding as planning, using incremental dependency analysis and change-impact analysis.
  - Validity checks passed on **5 of 6 repositories**, against 0 of 6 for baselines without planning.
  - Tasks span 2–97 files. — [arXiv:2309.12499](https://arxiv.org/abs/2309.12499)
  - The arXiv page lists no venue. To my bibliographic knowledge it was published at FSE 2024 (PACMSE, doi:10.1145/3643757) — [BIB, verify].

**Tests as specification**
- **TDD for code generation [PP/verify venue]:** Mathews & Nagappan (TGen; GPT-4, Llama 3; MBPP, HumanEval, CodeChef).
  - Including tests with the problem statement consistently solves more problems than omitting them.
  - Exact pass@k numbers were not retrieved. — [arXiv:2402.13521](https://arxiv.org/abs/2402.13521)

**Requirements quality and explicitness**
- **Flawed or ambiguous task descriptions [PP]:**
  - Code models cannot reliably tell clear from unclear descriptions (MCC −0.1 to 0.55).
  - Subtle description flaws significantly degrade correctness.
  - Models do not ask for clarification the way humans do. — [arXiv:2507.20439](https://arxiv.org/abs/2507.20439)
- **Orchid ambiguity benchmark [PP]:**
  - 1,304 tasks and 5,216 ambiguous variants covering lexical, syntactic, semantic and vagueness ambiguity.
  - Reports pervasive, substantial degradation and functional divergence across all evaluated models. — [arXiv:2604.21505](https://arxiv.org/abs/2604.21505)
- **Explicit behavioural obligations [PR per listing, verify]:** 72-participant experiment.
  - Failures cut by 47.2% (versus 8.7% for lightweight structure).
  - The 23-point overconfidence gap shrinks. — [arXiv:2611.20195](https://arxiv.org/abs/2611.20195)

**Context engineering and rules files**
- **Agent READMEs [PP]:** Chatlatanagulchai et al. analysed 2,303 context files from 1,925 repositories (Claude Code, Codex, Copilot). The files are not standardised templates but adaptable configuration that is actively maintained. — [arXiv:2511.12884](https://arxiv.org/abs/2511.12884)
- **Context engineering in OSS [PP]:** a related study of AGENTS.md adoption and content in open-source projects. — [arXiv:2510.21413](https://arxiv.org/abs/2510.21413) (not read in detail)
- **Evaluating AGENTS.md [PR, ICLR 2026 workshop oral]:** Gloaguen, Mündler, Müller, Raychev, Vechev (ETH/LogicStar). — [arXiv:2602.11988](https://arxiv.org/abs/2602.11988); [ICLR 2026](https://iclr.cc/virtual/2026/10018749)
  - Across agents and LLMs, context files **tend to reduce task success** compared with no repository context, and raise inference cost by **over 20%**.
  - LLM-generated files hurt; developer-written files slightly help.
  - Context files cause more exploration and testing.
  - Recommendation: omit LLM-generated files and keep only minimal requirements (e.g. specific tooling).
  - New benchmark: AGENTbench.
- **AGENTS.md efficiency [PP; written for ICSE JAWs 2026 workshop]:** Lulla, Mohsenimofidi, Galster, Zhang, Baltes, Treude. — [arXiv:2601.20404](https://arxiv.org/abs/2601.20404)
  - Setup: 10 repositories, 124 PRs, with and without AGENTS.md.
  - Median runtime **−28.64%** and output tokens **−16.58%**, with comparable task completion. These are associations.
- **Two-agent ablation [PR, REALM 2026 workshop]:** Khatri. — [arXiv:2607.27250](https://arxiv.org/abs/2607.27250)
  - Setup: Claude Code and Codex, 288 runs, 17 tasks, 3 repositories.
  - Context strategy "does not measurably move correctness"; effects are bounded to ≤10–15 percentage points by equivalence testing.
  - Agents fail on implementation skill, not missing repository knowledge.
  - Task difficulty is agent-specific (ρ = 0.75), which may explain earlier contradictions.

**Developer productivity**
- **METR RCT [PP, arXiv 2507.09089]:** 16 experienced OSS developers, 246 tasks in their own mature repositories, mainly using Cursor Pro with Claude 3.5/3.7 Sonnet.
  - Allowing AI **increased completion time by 19%**.
  - Developers forecast a 24% speedup and still believed afterwards that they had been ~20% faster.
  - Framed as a snapshot of early-2025 tools. — [METR blog](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/); [arXiv:2507.09089](https://arxiv.org/abs/2507.09089)

**Studies evaluating SDD directly (all [PP] unless noted)**
- Agarwal et al. 2026: practice study and the SpecMine corpus (470,795 spec files). Reports more reliable agents but higher planning and review costs, and spec decay. — [arXiv:2608.25202](https://arxiv.org/abs/2608.25202)
- Panda 2026: traceSDD vs Spec Kit vs OpenSpec on determinism and hallucination detection (numbers above). — [arXiv:2606.30689](https://arxiv.org/abs/2606.30689)
- Abdo & Brom 2026: audit trail of a gated multi-agent SDD workflow in Claude Code (numbers above). — [arXiv:2611.05094](https://arxiv.org/abs/2611.05094)
- Spec-driven contract-first test generation, SpecOps 2026: 77.8% / 56.7% win rates by LLM judge (snippet only). — [arXiv:2608.17177](https://arxiv.org/abs/2608.17177)
- Piskala 2026: conceptual guide, no data. — [arXiv:2602.00180](https://arxiv.org/abs/2602.00180)

### Inferences
- The evidence most relevant to SDD's core claim (writing explicit specs before generating code improves correctness) is reasonably strong at function level: self-planning, TDD prompts, explicitness. At repository level it is weaker and comes mostly from preprints.
- Context-file results conflict, but can be reconciled: files help **efficiency** (fewer wasted steps) when developer-written and minimal. They do not reliably help **correctness**, and bloated or LLM-generated files cost tokens. This supports the Thoughtworks "instruction bloat" caution and argues for short constitutions.
- The METR result warns that perceived benefit is not measured benefit. SDD claims need controlled measurement, not self-report. No RCT of an SDD tool exists yet.
- Every direct SDD evaluation found is a preprint, mostly small-N, and some are run on the authors' own projects (Abdo & Brom). The evidence base for SDD *as a methodology* is thin.

### Gaps
- No randomized or controlled study comparing SDD tools (spec-kit, Kiro, OpenSpec, BMAD, Tessl) against plain agent prompting on the same tasks with time and quality outcomes.
- Exact TGen pass@k figures and ClarifyCodeBench (arXiv 2607.00711) results were not retrieved.
- Agarwal et al.'s abstract gives no effect sizes; quantitative results would be in the full paper.
- No later METR follow-up (late 2025/2026) was checked in this session.

## Open problems

### Takeaway
Four open problems recur across opinion and evidence: (1) **spec drift/decay**; (2) **verifying spec–code conformance**, which is today mostly self-judged by the same model; (3) **spec review cost**; (4) **non-determinism**, including the trade-off between traceability and determinism.

### Cited Findings
- **Spec drift / decay:**
  - Implementation detail in specs makes them prone to decay.
  - Spec–code checks happen mostly at completion, not continuously. — [Agarwal et al. 2026](https://arxiv.org/abs/2608.25202)
  - The MDE history of model/code desynchronisation is the precedent. — [BIB] [Whittle et al. 2014](https://doi.org/10.1109/MS.2013.65)
- **Conformance verification:**
  - The orchestrator that judges its own checks is the weakest link: 11 of 247 checks found undeclared changes, but only 4 halts. — [Abdo & Brom 2026](https://arxiv.org/abs/2611.05094)
  - Per-line requirement citations make automated hallucination detection possible (86–88% detection, 0% false positives). — [Panda 2026](https://arxiv.org/abs/2606.30689)
  - Agents ignore or over-apply specs. — [Böckeler 2025](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- **Review cost:**
  - Reviewing many markdown files is worse than reviewing code. — [Böckeler 2025](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
  - Lengthy spec files are hard to review. — [Thoughtworks Radar](https://www.thoughtworks.com/radar/techniques/spec-driven-development)
  - Higher planning and review cost is reported by practitioners. — [Agarwal et al. 2026](https://arxiv.org/abs/2608.25202)
  - Context files raise inference cost by more than 20%. — [Gloaguen et al. 2026](https://arxiv.org/abs/2602.11988)
- **Non-determinism:**
  - Regenerating from the same spec gives different code; spec-as-source risks "inflexibility and non-determinism". — [Böckeler 2025](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
  - Measured: citation annotations reduce output determinism (d ≈ −0.7), and frameworks differ in determinism. — [Panda 2026](https://arxiv.org/abs/2606.30689)
- **Right-sizing:** heavy workflows are overkill for small tasks. — [Böckeler 2025](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html); experienced engineers get the most value, and instruction bloat is a risk. — [Thoughtworks Radar, Spec Kit](https://www.thoughtworks.com/radar/languages-and-frameworks/github-spec-kit)
- **Spec change management:** explicit specs reduce failures but produce regressions in more submissions after a requirement change. — [Onagh & Nayebi](https://arxiv.org/abs/2611.20195)

### Inferences
- Conformance checking needs an **independent verifier** (tests derived from the spec, a separate reviewer model, or deterministic tooling). Same-model self-checks are not enough.
- Requirement IDs and traceability help verification but add review load and variance. Methods have to pick a point on this trade-off curve.
- A mature SDD methodology would need: minimal, human-written persistent context; explicit behavioural obligations; executable acceptance checks; and continuous rather than end-of-task drift detection.

### Gaps
- No longitudinal study (months or years) of spec-anchored projects measuring drift was found.
- No measured data on human time spent reviewing specs versus code under SDD was found.
