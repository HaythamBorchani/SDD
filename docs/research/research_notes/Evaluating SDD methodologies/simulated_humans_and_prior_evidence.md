# Simulated humans in the loop and prior empirical evidence on SDD and agent workflows

Research date: 2026-12-10. Source labels: **[PR]** peer-reviewed (conference/journal), **[PP]** arXiv preprint (not yet confirmed peer-reviewed), **[V]** vendor or vendor-affiliated, **[P]** practitioner, **[R]** research-org report (non-peer-reviewed, e.g. METR). Items marked "(not re-verified this session)" come from prior knowledge, not from a page fetched for these notes.

## A1. How are user simulators in agent benchmarks built, how faithful are they, and what biases do they bring?

### Takeaway
The standard design (tau-bench, tau2-bench, Ambig-SWE) is an LLM prompted with a hidden scenario or full spec, a persona, and disclosure rules such as "answer only from the brief, otherwise say you don't know". These simulators are measurably unfaithful. They are more cooperative, polite and precise than humans, they make their own errors (16 to 47% of traces in tau2-bench), and changing the simulator LLM alone shifts agent success by about 9 points. Any benchmark that uses them has to treat the simulator as a controlled, reported variable.

### Cited Findings
- **tau-bench [PR, ICLR 2025]:** An LM-simulated user talks with a tool-using agent that has domain APIs and policy guidelines. The user is driven by a textual scenario description (hidden instruction). The paper introduces the pass^k metric for consistency across repeated trials. — [arXiv 2406.12045](https://arxiv.org/abs/2406.12045); [ICLR 2025 PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/1b126cc38b8638e07bef37e7b2bb72bf-Paper-Conference.pdf)
- The tau-bench repo defaults to gpt-4o as the user simulator with strategy `llm`. It also offers `react`, `verify` (a second LLM call checks that the simulated user's reply is satisfactory) and `reflection`. — [github.com/sierra-research/tau-bench](https://github.com/sierra-research/tau-bench)
- **tau2-bench [PR, ICML 2026; PP arXiv 2506.07982]:** This version adds a "dual-control" telecom domain in which both user and agent act on a shared environment. Manual annotation found user-simulator error rates of about 40% (retail) and 47% (airline), with 12% and 13% critical (preventing task completion). Telecom was 16%, with 6% critical, which the authors attribute to a structured action space rather than free natural-language instructions. The text also says "no critical errors" for telecom, which conflicts with the 6% figure, so check Table 2. Performance drops about 20% when the agent must guide a user instead of acting alone. — [arXiv 2506.07982](https://arxiv.org/pdf/2506.07982); [PMLR](https://proceedings.mlr.press/v306/barres26a.html)
- A community "verified" fork of tau2-bench exists, implying task and simulator fixes were needed. — [github.com/amazon-agi/tau2-bench-verified](https://github.com/amazon-agi/tau2-bench-verified)
- **Ambig-SWE [PR, ICLR 2026; PP arXiv 2502.13069]:** GPT-4o plays the GitHub issue reporter. It holds the full original issue, developer hints and the files to modify, while the agent sees only a GPT-4o-generated summary. The proxy follows four rules: answer only from information explicit in the issue, stay in character, be concise, and reply "I don't have that information" to anything unrelated or uncertain. It is capped at 3 turns. The authors say the goal is "not to simulate real users" but to inject information in a controlled way. — [arXiv 2502.13069v3](https://arxiv.org/html/2502.13069v3); [ICLR 2026 poster](https://iclr.cc/virtual/2026/poster/10009007)
- Ambig-SWE results on 500 SWE-bench Verified issues in Full, Hidden and Interaction settings, run in OpenHands:
  - Interaction improves on Hidden by up to 74% (relative).
  - Interaction recovers 89% (Sonnet 4), up to 80% (Sonnet 3.5, Haiku 3.5), 59% (DeepSeek) and 54% (Llama 3.1 70B) of Full-spec performance.
  - Without explicit prompting, models almost never ask questions.
  - Accuracy at detecting underspecification ranges from 0.47 to 0.89 depending on model and prompt. Qwen 3 Coder sits at 0.50 with 100% false negatives.
  - Questions asked per interaction range from 2.61 (Llama) to 6.02 (Qwen).
  - The authors credit gains mainly to actionable clarifying questions.

  — [arXiv 2502.13069v3](https://arxiv.org/html/2502.13069v3)
- The Ambig-SWE limitations admit that the simulated user may be more cooperative than real users, mitigated only by the turn cap. The same model (GPT-4o) serves as summarizer, user proxy and judge, which is a possible shared-model bias. — [arXiv 2502.13069v3](https://arxiv.org/html/2502.13069v3)
- **"Lost in Simulation" [PR, ACL 2026 / ICLR 2026; PP arXiv 2601.17087]:** Human study on 18 tau-bench retail tasks, with participants in the US, India, Kenya and Nigeria (about 40 per group).
  - Swapping only the simulator LLM moved agent success from 67.0% (Sonnet 3.7) to 75.9% (Sonnet 4.5).
  - Human success was 45.2%, with calibration error (ECE) of 15.1.
  - Simulators underestimated success on the hardest tasks and overestimated it on moderate and easy ones.
  - Simulated users asked questions in 18.8% of turns (humans 9.8%) and were polite in 39.2% (humans 19.9%).
  - Agents were blamed for 48.9% of simulated failures but 24.5% of human failures.
  - Simulators were least accurate for AAVE speakers (ECE 20.3).
  - Recommendations: report results across several simulator LLMs, validate against diverse human data, and be transparent about limits.

  — [arXiv 2601.17087v2](https://arxiv.org/html/2601.17087v2); [ACL Anthology](https://aclanthology.org/2026.acl-long.2192.pdf)
- **Sim2Real [PP]:** Ran the full tau-bench protocol with 451 real participants on 165 tasks and compared them against 31 LLM simulators (only the search snippet was read). — [arXiv 2603.11245](https://arxiv.org/html/2603.11245v1)
- **UserProxyBench [PP]:** Scores the user side separately. Nearly a quarter of successful trajectories contain a user-contract violation that task reward alone misses (only the search snippet was read). — [arXiv 2609.38043](https://arxiv.org/pdf/2609.38043)
- **Assistant bias [PP]:** LLM user simulators carry "assistant bias". They are too cooperative and rarely reproduce frustration or disengagement. Analyzed via a role vector in activations (snippet only). — [arXiv 2609.00608](https://arxiv.org/pdf/2609.00608)
- **Decision fidelity [PP]:** The tau-bench simulator cannot decline the goal, because willingness is a fixed input rather than a behavior (snippet only). — [arXiv 2606.20708](https://arxiv.org/pdf/2606.20708)
- **Non-collaborative simulators [PP]:** Inject deliberately non-collaborative user behaviors into tau-bench to stress agents. — [arXiv 2509.23124](https://arxiv.org/pdf/2509.23124)
- **ClarifyGPT [PR, FSE 2024] (not re-verified this session):** Detects ambiguous code-generation requirements via inconsistency among sampled solutions. It then asks clarifying questions, which are answered by an LLM-simulated user in the automated evaluation. — [arXiv 2310.10996](https://arxiv.org/abs/2310.10996)

### Inferences
- A simulator for SDD stakeholders should follow the Ambig-SWE pattern: a hidden full brief, an explicit "I don't have that information" fallback, concise in-character replies and a turn or question budget. It should also add tau-bench's `verify` step, a second LLM call that checks each reply against the disclosure rules.
- Because simulators are over-cooperative and over-precise, they likely **flatter** methods that ask many questions, which is exactly what SDD methods do (clarify steps, spec review). That is a direction-specific bias against the no-spec control, so it must be measured rather than assumed away.
- tau2-bench's lower error rate with a structured action space suggests constraining the stakeholder's outputs where possible. For example, approve or reject plus a reason code, and answers tied to IDs of facts in the brief, rather than free prose.
- Simulator-LLM choice is a confound of about 9 points in "Lost in Simulation". Fix one simulator model and version for all arms, and run a sensitivity check with a second simulator model.

### Gaps
- No simulator study specific to *software requirements stakeholders* (approving specs or plans) was found. All fidelity studies are customer-service (tau-bench) or issue reporters (Ambig-SWE).
- The full Sim2Real, UserProxyBench and assistant-bias papers were not read, only search snippets, so their numbers are unconfirmed.

## A2. How do you design a consistent simulated stakeholder that answers from a hidden brief and approves or rejects specs, and how do you measure and limit information leakage?

### Takeaway
Existing work controls leakage mostly through prompt rules ("answer only from the brief"). It rarely *measures* leakage. Ambig-SWE deliberately includes file locations in the hidden info and tracks their use, but runs no leakage analysis. A benchmark has to build its own leakage metric, for example the fraction of hidden-brief facts disclosed and whether anything disclosed lies outside the brief or is solution-level, and has to apply identical simulator configuration and budgets across arms.

### Cited Findings
- Ambig-SWE controls leakage with the "I don't have that information" fallback and the 3-turn cap. The paper reports no analysis of whether the proxy reveals the solution. The hidden info includes the list of files to modify, a deliberate solution-adjacent channel whose use is tracked. — [arXiv 2502.13069v3](https://arxiv.org/html/2502.13069v3)
- Ambig-SWE measures how much information the summary drops with ROUGE-1 recall 0.179, ROUGE-L recall 0.111, entity recall 0.085 and BERTScore F1 -0.111 against the full issue. Question quality uses an embedding-distance metric that weights all information equally, which the authors list as a limitation. — [arXiv 2502.13069v3](https://arxiv.org/html/2502.13069v3)
- In the tau-bench repo, the `verify` strategy adds an LLM check of each simulated-user reply. — [github.com/sierra-research/tau-bench](https://github.com/sierra-research/tau-bench)
- UserProxyBench defines "user-contract violations" (the simulator breaking its role or rules) and finds them in about 25% of *successful* trajectories. Rule-breaking by the simulator is therefore common and invisible to outcome metrics. — [arXiv 2609.38043](https://arxiv.org/pdf/2609.38043)
- "Lost in Simulation" shows that prompt-level persona tweaks such as limiting politeness improve calibration for some groups and worsen it for others. Persona changes are not neutral. — [arXiv 2601.17087v2](https://arxiv.org/html/2601.17087v2)
- In the Uvik practitioner benchmark, human engineers acted as the stakeholder. They had a 45-minute spec-phase cap, could answer questions and edit the spec, and every correction counted as an intervention. A task ended after a third intervention on the same problem. This is a usable rule set to mirror in a simulator. — [uvik.net SDD benchmark](https://uvik.net/blog/spec-driven-development-benchmark/) [V/P]

### Inferences
Proposed design, derived from the sources above rather than taken from any single paper:

1. **Hidden brief as atomic facts.** Write each task's brief as a numbered list of atomic facts, such as F1 to Fn, covering requirements, constraints, edge cases and acceptance criteria. It should contain no implementation hints (no file paths or function names) unless a real stakeholder would know them.
2. **Disclosure policy.** Answer only the question asked, cite fact IDs internally and disclose at most k facts per answer. Out-of-brief questions get "I don't know / your call". Never propose designs or code.
3. **Approval policy.** Approve or reject specs and plans with a deterministic rubric: a spec "passes" if it contradicts no fact and covers the facts marked must-have. Rejections return a reason category plus the facts violated. This keeps the stakeholder consistent across methods that produce different artifact formats.
4. **Leakage metrics.** Log every simulator turn and compute:
   - facts disclosed / facts in brief, per arm;
   - "unsolicited disclosure" rate, meaning facts given that the question didn't ask for;
   - an LLM-judge or regex flag for solution-level content (code, file paths, algorithm choice);
   - a rule-violation rate, UserProxyBench-style.

   Compare across arms. A method that extracts more facts by asking better questions is legitimate. A simulator volunteering facts is leakage.
5. **Consistency.** Use the same simulator model, version, temperature, prompt and budgets for all arms. Add a `verify` pass. Run repeated trials (pass^k-style) and a second simulator model as a sensitivity check.
6. **Fairness to no-spec arms.** The control should have the same access to the stakeholder, for example by being allowed to ask questions. Otherwise SDD arms gain from the information channel rather than from the method. Ambig-SWE shows the information channel alone is worth up to 74% relative improvement.

### Gaps
- No published leakage metric for simulated users in coding benchmarks was found.
- No study compares spec-approval behavior of simulated and human reviewers.

## A3. How should interventions be counted and weighted as a cost?

### Takeaway
No standard exists. Current practice counts interventions (Uvik), questions per episode (Ambig-SWE) or wall-clock developer time (METR). A defensible benchmark should report raw counts by type, plus a human-minutes proxy whose weights are calibrated in a small human study.

### Cited Findings
- **Uvik [V/P]** reports:
  - interventions, where each spec correction counts as one;
  - "rework rounds" per ticket, where each send-back after "done" counts as one: Spec Kit 0.62, Kiro 0.64, BMAD 0.46, OpenSpec 0.52, control 0.74;
  - spec overhead in minutes: 18, 16, 28, 12 and n/a respectively;
  - median time to merge: 44, 41, 55, 36 and 29 minutes.

  — [uvik.net](https://uvik.net/blog/spec-driven-development-benchmark/)
- Ambig-SWE counts questions per interaction, from 2.61 to 6.02 by model, and caps turns at 3. — [arXiv 2502.13069v3](https://arxiv.org/html/2502.13069v3)
- METR measures developer wall-clock time per task, self-reported in the later study. It notes time tracking became unreliable when developers did other work while agents ran, which matters for any human-minutes proxy in agentic workflows. — [METR Feb 2026 update](https://metr.org/blog/2026-02-24-uplift-update/) [R]

### Inferences
- Suggested cost model. Count each event type separately:
  - clarification answer;
  - spec or plan approval;
  - spec or plan rejection with feedback;
  - mid-build correction;
  - post-"done" rework round.

  Convert to human minutes using per-type weights. One approach is reading time based on the number of words in the artifact to review (e.g. about 200 to 250 words per minute) plus a fixed overhead per event. Calibrate the weights from a timed human pilot. Report the raw counts too, so readers can reweight.
- Reading or reviewing large specs is the dominant cost for heavy methods. In Uvik, BMAD specs are 188 lines against OpenSpec's 93, and BMAD had the highest spec overhead. Artifact length should enter the weight.

### Gaps
- No validated conversion from intervention counts to human minutes was found in the literature.

## A4. When should real humans be used instead?

### Takeaway
Use real humans for a small calibration study. It should estimate (a) the gap between simulator and human in approvals, answers and outcomes per method, and (b) the minutes per intervention type. The evidence shows simulators misestimate success and are demographically uneven, and METR's RCT experience shows human studies suffer severe selection and compliance problems at scale.

### Cited Findings
- Simulators misestimate human-condition success: humans 45.2% with ECE 15.1, and simulators underestimate the hardest tasks while overestimating easier ones. — [arXiv 2601.17087v2](https://arxiv.org/html/2601.17087v2)
- Sim2Real runs the full protocol with 451 humans as a reference for 31 simulators, a template for calibration. — [arXiv 2603.11245](https://arxiv.org/html/2603.11245v1)
- **METR early-2025 RCT [R; PP arXiv 2507.09089]:** 16 experienced OSS developers worked 246 tasks. Allowing AI increased completion time by 19% (95% CI +2% to +39%), whereas developers forecast a 24% speedup and afterwards believed in a 20% speedup. — [METR blog](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/); [arXiv 2507.09089](https://arxiv.org/pdf/2507.09089)
- **METR late-2025 follow-up (published 2026-02-24) [R]:** 57 developers (10 returning, 47 new), 143 repos, 800+ tasks, $50/hour against $150 previously. Estimates were -18% (CI -38% to +9%) for returning developers and -4% (CI -15% to +9%) for new ones. METR reports these as "speedup" figures, but the page does not define the sign convention, so it is unclear whether negative means faster or slower. Both CIs include zero. The page says that, with these selection problems, the result is likely a lower bound on the true productivity effect. Problems included:
  - developers declining to participate;
  - 30 to 50% of surveyed developers withholding tasks they didn't want to do without AI;
  - unreliable time tracking while agents ran.

  The planned redesign includes fixed assigned tasks, shorter intensive experiments and developer-level randomization. — [METR update](https://metr.org/blog/2026-02-24-uplift-update/)

### Inferences
- Human studies are worth it for calibration, not as the main benchmark. For example, 3 to 5 people on about 10 tasks across all arms, mirroring Uvik's 10-ticket rerun to estimate noise, give per-method simulator-vs-human deltas for approval rate, number of answers, outcome and minutes.
- Use fixed, assigned tasks, as in METR's lesson, and measure perceived as well as actual effort. Perception diverges strongly from measurement (METR's +19% actual against a believed -20%).
- Use humans whenever a method's value depends on judgment the simulator can't give, such as rejecting a spec that is plausible but wrong. Simulators are over-cooperative.

### Gaps
- No study measuring simulator vs human *spec reviewers* was found.
- No guidance was found on the minimum human sample size for calibrating a simulator in software tasks.

## B1. Existing quantitative comparisons of SDD tools and agent development workflows

### Takeaway
Direct evidence is thin. The only head-to-head SDD tool benchmark found is vendor-affiliated (Uvik). It shows spec arms merging 80 to 84% against 72% for the control, at higher time cost, with gains concentrated on large and feature tickets. The only peer-reviewed SDD-claims test (ESEM 2026) finds a null effect of specification artifacts on defects, but it measures issue and ticket links, not SDD tool output. Adjacent evidence is mixed:
- AGENTS.md files give no success gain and cost more than 20% extra;
- explicit plans help when they are followed, and bad plans hurt;
- tests in the prompt help on function-level benchmarks;
- human productivity RCTs are inconclusive.

### Cited Findings
**SDD tools head-to-head**
- **Uvik Software SDD Benchmark 2026 [V/P, vendor-affiliated; transparent but self-published]:**
  - **Setup.** 50 brownfield Python tickets from 5 private client repos. Arms: Spec Kit 1.0, Kiro, BMAD 6.x, OpenSpec and a no-spec control. All used claude-sonnet-5, but Kiro ran in its own IDE, so its harness differed.
  - **Merges:** Spec Kit 40, Kiro 41, BMAD 41, OpenSpec 42, control 36 (of 50).
  - **Cost per merged ticket:** $3.33, $2.35, $4.23, $2.71 and $2.43.
  - **Review defects per merged ticket:** 0.57, 0.39, 0.49, 0.40 and 0.86.
  - **Breakdowns:** On large tickets, spec arms merged 80% against 50% for the control. On small tickets, the best spec arm and the control both merged 85%. Bug fixes and refactors showed no gain.
  - **Spec quality:** Specs scoring 6+ of 8 on the completeness checklist merged 89.3%, against 60.0% for weaker specs.
  - **Noise:** The stated noise band is about ±10 points on merge rate. Each category cell has n=10.
  - **Data:** Raw CSV claimed under CC BY 4.0 but not verified.
  - **Conflicts of interest:** Uvik sells AI engineering services, its staff ran the study, and the page's dates are inconsistent.

  — [uvik.net](https://uvik.net/blog/spec-driven-development-benchmark/)
- A secondary write-up of the Uvik data argues that the frameworks are statistically indistinguishable from each other, and that each arm merged a different ticket set, so time comparisons are not clean (paywalled, snippet only). — [levelup.gitconnected.com](https://levelup.gitconnected.com/spec-driven-development-frameworks-a-year-later-pattern-families-measurements-and-a-choice-matrix-125bcddf1e64) [P]
- **Hill, "Specification Artifacts in Open-Source Pull Request Workflows Do Not Reduce Defects" [PR, ESEM 2026, Software Engineering in Practice track]:**
  - **Data.** 88,052 non-bot PRs from 119 OSS repos in 17 languages, April 2025 to April 2026. 24,298 PRs (27.6%) are "spec'd", and 97.5% of those are identified by an issue or ticket reference. No repository in the sample commits SDD tool output.
  - **Results.** None of the 5 vendor-derived hypotheses are supported.
    - After propensity score matching, the difference in defect introduction is -0.6pp (p=0.133).
    - Rework shows no protective effect (+1.2pp within-author, +0.5pp matched).
    - Spec quality predicts neither defects (p=0.164) nor rework (p=0.860).
    - Specs do not constrain the scope of AI-tagged changes (p=0.997).
    - Specs proxy for task complexity.
  - **Methods.** LLM-scored spec quality (Claude Haiku) agreed only moderately with humans (Spearman 0.42). The sample was purposive and collection used optional stopping.
  - **Claims audit.** The paper states that no SDD vendor has published empirical evidence for its quality claims. It audits academic SDD claims such as a "50% error reduction" traced back to a blog post.
  - **Data.** A replication package is on Zenodo.

  — [ESEM 2026 PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol394-esem2026/LIPIcs.ESEM.2026.84/LIPIcs.ESEM.2026.84.pdf); [dataset](https://doi.org/10.5281/zenodo.19415187)
- Practitioner reports that Hill cites (not independently fetched):
  - Eberhardt found Spec Kit about 10x slower than iterative development, producing thousands of lines of spec markdown and still buggy code.
  - Marri reports a 73% security-defect reduction from constitutional specs, on a single project with n=1.
  - Zietsman ran small planted-bug experiments that are "directional, not statistically significant".

  — [ESEM 2026 PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol394-esem2026/LIPIcs.ESEM.2026.84/LIPIcs.ESEM.2026.84.pdf) [P, via PR]
- **Vendor claims, as quoted by Hill.** GitHub's Spec Kit blog promises "less guesswork, fewer surprises, and higher-quality code". Kiro claims "fewer iterations and higher accuracy". The GitHub Copilot Academy lists "reduced rework". None of these come with published data. — [ESEM 2026 PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol394-esem2026/LIPIcs.ESEM.2026.84/LIPIcs.ESEM.2026.84.pdf) [V claims]

**Context files (AGENTS.md)**
- **Gloaguen et al. [PR, ICLR 2026; PP arXiv 2602.11988]:** Context files, whether LLM-generated or developer-written, generally do not improve task success, and they raise inference cost by more than 20% on average. The paper's HTML text reportedly describes a marginal negative effect for LLM-generated files and a marginal non-significant gain for developer-written ones (from a search snippet). Traces show the instructions are followed and lead to more testing and exploration. — [arXiv abs](https://arxiv.org/abs/2602.11988); [HTML](https://arxiv.org/html/2602.11988)
- **Galster et al. [PP arXiv 2601.20404]:** 10 repos and 124 PRs, with and without AGENTS.md, measuring wall-clock time and tokens. Headline numbers not confirmed. — [arXiv 2601.20404](https://arxiv.org/html/2601.20404)
- **Khatri [PP arXiv 2607.27250]:** 17 tasks, 3 repos and 288 runs with Claude Code and Codex. Context strategy did not measurably change correctness. Snippet only, so verify the listing. — [arXiv 2607.27250](https://arxiv.org/pdf/2607.27250)

**Planning (plan-first)**
- **Liu et al., "From Plan to Action" [PP arXiv 2604.12147]:** 21,120 SWE-agent trajectories, 4 LLMs, 8 plan variations, on SWE-bench Verified and Pro. Findings:
  - a standard plan improves resolution;
  - periodic plan reminders reduce violations and improve success;
  - "a subpar plan hurts performance even more than no plan at all";
  - early task-specific phases can hurt when they conflict with the model's own strategy.

  The abstract gives no effect sizes. — [arXiv 2604.12147](https://arxiv.org/abs/2604.12147)
- **Fan et al., "An Empirical Study of Harness Design for Coding Agents" [PP arXiv 2609.20804]:** On SWE-bench Verified and Terminal-Bench 2.1, planning acts as an accuracy scaffold for weaker models but is "a cost saver for stronger models, with little change in accuracy". — [arXiv 2609.20804](https://arxiv.org/abs/2609.20804)
- **RigorBench [PP]:** Agents often start coding right after reading the spec. Planning fidelity rises sharply (+0.57) when an explicit planning step is required (snippet only). — [arXiv 2606.22678](https://arxiv.org/pdf/2606.22678)
- A plan-then-code pipeline underperformed its baseline by 2.4pp on HumanEval+. Source attribution is uncertain: the search snippet suggests [arXiv 2607.10569](https://arxiv.org/abs/2607.10569) [PP], but it was not verified.

**Test-driven prompting**
- **Mathews & Nagappan, "Test-Driven Development for Code Generation" [PP arXiv 2402.13521]:** Including tests in the prompt raises success on MBPP and HumanEval (and on CodeChef in v1) with GPT-4 and Llama 3. TGen iteratively refines code until it passes the tests. Exact percentages were not extracted. — [arXiv 2402.13521](https://arxiv.org/html/2402.13521v2)
- **Piya & Sullivan, LLM4TDD [PP]:** TDD-style prompting with ChatGPT on LeetCode. — [arXiv 2312.04687](https://export.arxiv.org/pdf/2312.04687)

**Clarification and interactivity as a workflow**
- Ambig-SWE (see A1): asking a simulated user recovers 54 to 89% of full-spec performance on underspecified issues. It is the strongest controlled evidence that SDD-like "clarify first" steps pay off when specs are underspecified. — [arXiv 2502.13069v3](https://arxiv.org/html/2502.13069v3)

**Human productivity with AI**
- METR RCTs (see A4): +19% completion time in early 2025, then an inconclusive and selection-biased follow-up in late 2025. — [METR](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/); [METR update](https://metr.org/blog/2026-02-24-uplift-update/)

### Inferences
- The evidence converges on "structure helps conditionally":
  - specs and plans help on larger, feature-type or underspecified tasks (Uvik large tickets, Ambig-SWE);
  - they help weaker models more than stronger ones (Fan et al.);
  - they hurt when wrong or bloated (Liu et al.; Eberhardt via Hill);
  - they cost more tokens and time (Uvik, Gloaguen).

  A benchmark should stratify by task size, task type and degree of underspecification.
- Uvik's spec-quality finding (89.3% vs 60.0%) and Liu's "a subpar plan is worse than none" both suggest *spec quality* is a mediator worth measuring directly.
- Hill's null shows that observational repo mining can't test SDD tools, because no repo commits their output. Controlled experiments are required.

### Gaps
- No peer-reviewed controlled experiment comparing Spec Kit, Kiro, BMAD or OpenSpec was found.
- No vendor (GitHub, AWS, BMAD, OpenSpec) has published its own quantitative evaluation. Hill states that none exist.
- Exact effect sizes for Mathews & Nagappan, Liu et al. and Fan et al. were not extracted (abstracts only).
- Several 2026 preprints (Khatri, RigorBench, plan-then-code) were seen only as snippets.

## B2. What gaps could our benchmark fill?

### Takeaway
No public, reproducible, multi-arm benchmark yet compares SDD methods with a *simulated, leakage-audited stakeholder*, equal information access for the control, intervention-cost accounting, stratification by task size and underspecification, and human calibration. Each existing source covers only one or two of these.

### Cited Findings
- The only SDD head-to-head uses private client code and unequal harnesses (Kiro in its own IDE), has n=10 per category with ±10pp noise, and comes from a vendor. — [uvik.net](https://uvik.net/blog/spec-driven-development-benchmark/)
- The peer-reviewed SDD test cannot observe SDD tool output and relies on issue links. "SDD tool adoption itself remains untested". — [ESEM 2026](https://drops.dagstuhl.de/storage/00lipics/lipics-vol394-esem2026/LIPIcs.ESEM.2026.84/LIPIcs.ESEM.2026.84.pdf)
- Simulator studies show agent outcomes depend on the simulator model (about 9pp) and miscalibrate on hard tasks. No coding benchmark reports simulator sensitivity. — [arXiv 2601.17087v2](https://arxiv.org/html/2601.17087v2)
- Ambig-SWE gives no leakage analysis and uses the same model as summarizer, proxy and judge. — [arXiv 2502.13069v3](https://arxiv.org/html/2502.13069v3)
- METR shows human RCTs are hard to run as tools change (selection effects), which argues for fixed-task, agent-centric benchmarks with small human calibration. — [METR update](https://metr.org/blog/2026-02-24-uplift-update/)

### Inferences
Concrete contributions our benchmark could make:
1. An open task set with hidden fact-level briefs, and deliberately underspecified prompts at graded levels.
2. One shared stakeholder simulator for all arms, including the control, with published prompts, fact-disclosure logs, leakage metrics and a second-simulator sensitivity run.
3. Identical harness and model across arms, avoiding Uvik's Kiro confound, or an explicit harness factor.
4. Outcomes:
   - hidden-test pass rate;
   - rubric-scored spec quality as a mediator;
   - tokens and cost;
   - intervention counts by type plus calibrated human minutes;
   - spec drift.
5. Repeated trials with pass^k-style reliability and confidence intervals.
6. A small human calibration study on a subset, reporting simulator-human deltas per arm.

### Gaps
- It is unknown whether any non-public industry benchmarks of SDD tools exist. None were found.
