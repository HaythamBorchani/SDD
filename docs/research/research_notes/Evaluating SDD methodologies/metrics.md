# Metrics for evaluating AI-agent software-development methodologies (comparing SDD workflows)

Research date: 2026-12-10. Note on sources: many of the 2026 arXiv preprints below were seen only through search-result abstracts or snippets, not read in full. They are flagged "(snippet-level)" where that applies. Only arXiv 2610.14768 and the major 2023–2025 papers were checked against their abstract pages or well-known primary pages.

## Functional correctness (outcome metrics)

### Takeaway
Use the pass rate on a **hidden, held-out acceptance test suite** that the agent never sees as the primary outcome. Report it over several independent runs as both pass@1 (the mean) and pass^k (consistency). Test-suite weakness is the main threat: benchmark studies show that weak tests inflate pass rates by several percentage points. Make the hidden suite strong (including end-to-end/API tests), and measure the agent's own tests by mutation score, not coverage.

### Cited Findings
- τ-bench (Yao et al., ICLR 2025) introduced **pass^k**: the probability that an agent succeeds on *all* k independent trials of a task, averaged over tasks, with an unbiased estimator from n trials. pass@k, by contrast, is the probability that at least one of k trials succeeds. It suits code generation with unit tests, while pass^k targets reliability/consistency — [τ-bench paper](https://arxiv.org/pdf/2406.12045)
- In τ-bench, gpt-4o's pass^1 was about 61% on τ-retail and about 35% on τ-airline. pass^8 on τ-retail fell to about 25%, showing a large gap between average and consistent performance — [τ-bench paper](https://arxiv.org/pdf/2406.12045); [ICLR proceedings](https://proceedings.iclr.cc/paper_files/paper/2025/file/1b126cc38b8638e07bef37e7b2bb72bf-Paper-Conference.pdf)
- ReliabilityBench extends pass^k with robustness to perturbations and fault injection. It notes that τ-bench covers only the consistency dimension — [ReliabilityBench](https://arxiv.org/html/2601.06112v1)
- "Beyond pass@1: A Reliability Science Framework for Long-Horizon LLM Agents" argues for reliability metrics beyond single-run success (snippet-level) — [arXiv 2603.29231](https://arxiv.org/pdf/2603.29231)
- Weak tests inflate pass rates. UTBoost found 36 SWE-bench task instances with insufficient tests and 345 erroneous patches labeled as passing. The corrections affected 40.9% of SWE-Bench Lite and 24.4% of SWE-Bench Verified leaderboard entries, with 18 and 11 ranking changes — [UTBoost, ACL 2025](https://arxiv.org/abs/2506.09289)
- Wang et al. found that 7.8% of SWE-bench Verified patches counted as "correct" failed the full developer test suite. Also, 29.6% of plausible patches behaved differently from the ground truth. Resolution rates were inflated by about 6.4 percentage points — [Are "Solved Issues" in SWE-bench Really Solved Correctly?](https://arxiv.org/abs/2503.15223)
- BaxBench evaluates generated backends end to end, through their HTTP endpoints only (functional tests plus expert-written security exploits in Docker). This makes the tests framework- and language-agnostic. It has 392 tasks (28 scenarios × 14 frameworks). Even the best model (o1) reached only about 60% correctness, and more than 60% of solutions were incorrect or insecure — [BaxBench, ICML 2025](https://arxiv.org/abs/2502.11844); [PMLR](https://proceedings.mlr.press/v267/vero25a.html)
- Mutation score versus coverage for the agent's own tests: the MutGen authors report generated tests with 100% line and branch coverage but only a 4% mutation score, and argue that mutation score is the stricter measure of fault detection — [MutGen, arXiv 2506.02954](https://arxiv.org/html/2506.02954v6)
- In a study of class-level LLM-generated Python tests, mutation score correlated only weakly with line coverage (r=0.11) and branch coverage (r=0.10). Coverage sat near its ceiling while mutation score still varied (snippet-level) — [arXiv 2609.24341](https://arxiv.org/pdf/2609.24341)
- A replicability study re-runs the Inozemtseva/Papadakis analyses (coverage versus mutation score versus real-fault detection) on LLM-generated suites. Its results were not visible in the snippet — [arXiv 2607.22880](https://arxiv.org/pdf/2607.22880)
- In a Google study of spec-driven test generation on 90 historical production bugs, a spec-driven agent reached a 63.2% detection rate at k=5, versus 53.4% for the baseline agent. The study also introduces a "Contract Coverage" metric (snippet-level) — [Grounding AI Agents in Contracts](https://arxiv.org/html/2608.17177); [Google Research page](https://research.google/pubs/grounding-ai-agents-in-contracts-an-empirical-evaluation-of-spec-driven-test-generation/)

### Inferences
- **Partial credit:** report the *fraction of hidden acceptance tests passed* per run alongside binary "all pass". Binary success is too coarse for small samples, while the fraction separates near-misses from total failures. Map each hidden test to a requirement ID so that partial credit becomes "requirements satisfied".
- **End-to-end versus unit:** hidden tests should exercise the public interface (CLI/HTTP/API) in the BaxBench style. Then they do not depend on the internal structure the agent chose, and they stay valid across workflows that produce different architectures.
- Because SDD workflows produce their own tests from `validation.md`, the agent's tests are part of the treatment. Score them with mutation score (for example mutmut/Stryker/PIT), not coverage.
- Agent runs are stochastic, so use n ≥ 3–5 runs per task per workflow and report pass^k. A methodology whose main promise is predictability (as SDD claims) should show its advantage mainly on pass^k, not pass@1.

### Gaps
- I found no study that validates hidden-acceptance-test pass rate against human-judged "real quality" for greenfield, multi-file agent builds. The evidence mostly concerns benchmark inflation (SWE-bench).
- I could not read the results of the replicability study (2607.22880).

## Code quality and maintainability (quality metrics)

### Takeaway
Static metrics are cheap and fully automatable, but individually they are weak predictors of understandability. On small generated codebases, the most defensible signals are duplication, lint/type-error counts, and security findings confirmed by exploits or majority vote. Treat complexity as a secondary, distribution-level signal. Large-scale evidence (GitClear, a vendor source) points to more duplication and churn in the AI era.

### Cited Findings
- Cognitive Complexity: a meta-analysis of about 24,000 understandability evaluations of 427 snippets found that it correlates positively with comprehension time and with subjective understandability ratings. Results for correctness and physiological measures were mixed — [Muñoz Barón, Wyrich, Wagner, ESEM 2020](https://arxiv.org/abs/2007.12520)
- Later work is more sceptical. A replication by Lavazza et al. found that other existing measures perform as well as Cognitive Complexity or better. A study of junior developers found that neither cyclomatic nor cognitive complexity predicts understandability well (search-summary level) — [arXiv 2303.07722](https://arxiv.org/html/2303.07722v2)
- GitClear's 2025 report analyzed 211M changed lines from 2020–2024. The frequency of duplicated blocks of five or more lines rose about 8x during 2024. 2024 was also the first year in which copy/paste within commits exceeded "moved" (refactored) code — [GitClear 2025 research](https://www.gitclear.com/ai_assistant_code_quality_2025_research); [DevClass coverage](https://www.devclass.com/ai-ml/2025/02/20/ai-is-eroding-code-quality-states-new-in-depth-report/1626250)
- GitClear's 2026 "Maintainability Gap" report (623M changes, 2023–2026) reports code-block duplication up 81% and two-week code churn up 15% — [GitClear 2026](https://gitclear.com/the_ai_code_quality_maintainability_gap)
- Caveat: GitClear sells code analytics, and secondary coverage quotes different duplication multipliers (8x versus about 10x) depending on the metric definition — [DEV commentary](https://dev.to/brandincanfield/the-year-duplicated-code-rose-8x-43n0); [LeadDev](https://leaddev.com/ai/code-maintainability-plummets-in-the-ai-coding-era)
- Security SAST reliability on LLM code: in 1,080 LLM-generated samples, only about 65% of Semgrep reports and 61% of CodeQL reports matched human-validated ground truth — [arXiv 2602.05868](https://arxiv.org/html/2602.05868v1)
- On BaxBench apps, Semgrep flagged only 32.4% of exploitable apps from one model, and its flags were barely better than chance (snippet-level) — [arXiv 2611.26312](https://arxiv.org/pdf/2611.26312)
- A large study of SWE-bench patches used Semgrep, Bandit and CodeQL with majority voting to suppress false positives. It found that a standalone LLM introduced about 9x more new vulnerabilities than developers — [arXiv 2507.02976](https://arxiv.org/html/2507.02976v1)
- BaxBench-style exploit tests detect real, exploitable vulnerabilities, not just static findings — [BaxBench](https://arxiv.org/abs/2502.11844)

### Inferences
- For small codebases (a few kLOC), absolute counts are noisy. Normalize per kLOC and compare *distributions* across n runs. Key signals: (a) duplication % (jscpd/PMD CPD), (b) lint violations per kLOC with a fixed ruleset (ruff/eslint), (c) type-checker errors (mypy --strict/tsc), which should be close to zero and are a strong hygiene signal, (d) max and p90 cognitive complexity per function, (e) exploit-confirmed security failures, or SAST findings confirmed by two or more tools.
- Do not report raw single-tool SAST counts as a "security score", because of the precision problems above. Prefer a small set of scenario-specific exploit tests, as in BaxBench.
- Coverage is cheap but saturates. Keep it only as a sanity gate (for example ≥80%), not as a quality metric.

### Gaps
- I found no peer-reviewed, non-vendor study that replicates GitClear's duplication and churn trends, and none that links static metrics of *greenfield agent-generated* small projects to later maintenance cost (see Evolvability for the closest proxy).

## Efficiency (efficiency metrics)

### Takeaway
Tokens (input/output/cached), dollar cost, wall-clock time, agent turns and tool calls are all logged automatically by agent harnesses. The most decision-relevant combined metric is **cost per successful task**, or cost per passing hidden test. Self-reported speed is unreliable.

### Cited Findings
- In the METR RCT (16 experienced OSS developers, real issues), allowing AI *increased* completion time by 19%. Developers forecast a 24% speed-up beforehand and still believed in a 20% speed-up afterwards — [METR blog](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/); [arXiv 2507.09089](https://arxiv.org/pdf/2507.09089)
- The "productivity–reliability paradox" paper argues that AI raises individual output metrics (task speed) while system-level dependability (change failure rate, churn, defect density) can degrade. Its evaluation of GitHub Spec Kit uses mutation scores, compilation success and regression safety (snippet-level, small pilot) — [arXiv 2605.01160](https://arxiv.org/html/2605.01160v1)

### Inferences
- SDD adds upfront spec-writing tokens and time. A fair comparison must count *all* phases (spec, plan, implement, rework) and divide by successful outcomes, because a raw token comparison will always penalise SDD.
- Measure efficiency from logs, never from participant estimates, given the METR perception gap.
- Report the median and IQR across runs, since agent cost distributions are long-tailed.

### Gaps
- I did not find a peer-reviewed paper that validates "cost per passing test" or "tokens per task" as a methodology-comparison metric. These are inferred engineering conventions, not literature-backed.

## Process and human effort (process metrics)

### Takeaway
Count human interventions (approvals, corrections, clarification answers) and time-to-review from logs. Approximate spec review cost by spec length and readability. Rate the relevance of clarification questions with a rubric or judge. Literature on these specific measures for SDD is thin and mostly preprints.

### Cited Findings
- "A Gated Spec-Driven Workflow: An Audit-Trail Study of Coding-Agent Work" studies agent work through audit trails of a gated SDD process. Its metrics could not be read from the snippet — [arXiv 2611.05094](https://arxiv.org/pdf/2611.05094)
- An artifact-based analysis of vibe coding versus specification-driven agentic development offers a measurement protocol and reproducible artifact metrics. It reports that direct prompts expose far fewer requirement dimensions than structured specs, and explicitly does not claim a controlled productivity result (snippet-level) — [Zenodo 20849295](https://zenodo.org/records/20849295)
- A process taxonomy compares frameworks that support AI software-development agents (snippet-level) — [arXiv 2606.04967](https://arxiv.org/pdf/2606.04967)
- In τ²-bench (per secondary coverage), a simulated user acts on the environment, which offers a way to automate human-interaction measurement. Secondary coverage also claims that single-attempt accuracy overstates pass^8 by 30+ points; treat that claim as unverified — [Splunk blog](https://www.splunk.com/en_us/blog/artificial-intelligence/agent-evaluation-tool-calling-planning.html)

### Inferences
- Metrics to automate: (1) number of human messages or interventions per task, split into approval, correction and answer; (2) number of clarification questions, and the share a rubric/LLM judge rates as "would change the implementation if answered differently"; (3) spec words and Flesch-Kincaid/other readability scores × an assumed reading speed (about 200–250 wpm for technical text, an assumption I did not verify) as a review-time proxy; (4) rework = lines changed after first "done" claim, or the number of fix iterations after the first run of the hidden tests.
- Use a scripted or simulated human, τ²-bench style, so that intervention counts are comparable across workflows.

### Gaps
- I found no validated study that links spec length or readability to actual human review time for agent specs, or that measures the relevance of clarification questions.

## Spec quality and traceability (spec metrics)

### Takeaway
Requirement-to-test traceability coverage (the share of requirement IDs with at least one passing hidden test and one agent test) is automatable and directly relevant to SDD. Requirement smell detection based on ISO 29148 (Smella and successors) gives an automated ambiguity signal, though precision is moderate. Spec–code drift can be measured by re-running spec-derived acceptance tests after later changes.

### Cited Findings
- Femmer et al. derived "requirements smells" from ISO/IEC/IEEE 29148 language criteria (for example ambiguous adverbs and vague pronouns) and implemented them in the Smella tool. Detection averaged 59% precision at 82% recall, with high variance. The authors stress that whether a smell is a real problem must be decided in context — [Rapid QA with Requirements Smells](https://arxiv.org/abs/1611.08847)
- Follow-ups: automated smell detection plus fix recommendations (Veizaga, Shin, Briand) — [arXiv 2305.07097](https://arxiv.org/abs/2305.07097); a 2024 detector reported to outperform Smella on nearly 1,000 requirements — [arXiv 2403.17479](https://arxiv.org/pdf/2403.17479v1.pdf); a deep-learning detector using ISO 29148 criteria as labels — [arXiv 2108.03087](https://arxiv.org/pdf/2108.03087); a characterization of requirements smells — [arXiv 2404.11106](https://arxiv.org/html/2404.11106v1)
- "Contract Coverage" was proposed for measuring how well AI-generated specs capture business logic (snippet-level) — [arXiv 2608.17177](https://arxiv.org/html/2608.17177)
- Structured specifications expose more requirement dimensions than direct prompts (snippet-level) — [Zenodo 20849295](https://zenodo.org/records/20849295)

### Inferences
- Spec metrics to automate: (a) **traceability coverage**: requirement IDs referenced by ≥1 check in `validation.md` and covered by ≥1 passing test; (b) **smell density**: Smella-style smells per 100 requirements, with a dictionary/regex detector for weak words, passive voice, vague quantifiers and unbounded "etc."; (c) **conformance**: hidden acceptance pass rate *per requirement*; (d) **drift**: after a follow-up change, the share of earlier requirements whose tests still pass, and whether the spec files were updated in the same change (git diff check).
- Smell precision is about 59%, so use smell density as a comparative signal between workflows, not as an absolute quality score.

### Gaps
- I found no validated metric for "spec–code drift" in agentic SDD beyond regression-based proxies. ISO 29148 characteristics such as necessity and feasibility have no reliable automated measure that I found.

## Evolvability (follow-up changes and regressions)

### Takeaway
There is now a small, direct literature. Evolvability can be measured by running a follow-up change request on the codebase each workflow produced, then scoring (a) follow-up resolution on hidden tests and (b) regressions in earlier tests. Inherited test failures, not "messier code", drive most of the downstream cost.

### Cited Findings
- Pan et al. ran each later maintenance task twice: from developer history and from the agent's own earlier changes (1,996 paired events, five coding systems, two backbones). Starting from agent history reduced later-task resolution by 5.6 pp on average, and by 14.0 pp when earlier tests must also pass. Two-thirds of agent-history starting repos already failed earlier tests. When inherited code passed earlier tests, the gap disappeared (+2.7 pp, 95% CI [-0.5, +6.1]). The authors recommend that evaluations include agent-produced history — [Do Modifications Made by Coding Agents Make Subsequent Software Maintenance Harder?, arXiv 2610.14768](https://arxiv.org/abs/2610.14768)
- SWE-CI: 100 tasks from 68 repos (base→target commit), with up to 20 CI iterations driven by an Architect–Programmer agent pair. It defines a **zero-regression rate** (a regression is a change that breaks a previously passing test) and **EvoScore** for functional correctness over the evolution sequence. Most models solved fewer than 50%. Secondary reports that most models had a zero-regression rate below 0.25 were not verified against the paper's tables — [SWE-CI, arXiv 2603.03823](https://arxiv.org/pdf/2603.03823); [secondary: PulseMark](https://pulsemark.ai/swe-ci-benchmark-ai-coding-agents-maintenance-regression/)
- Other evolution benchmarks: SWE-EVO (long-horizon evolution) — [arXiv 2512.18470](https://arxiv.org/pdf/2512.18470); SWE-Shift (evolving workspaces) — [arXiv 2610.32196](https://arxiv.org/pdf/2610.32196); benchmarking under evolving requirements — [arXiv 2610.35488](https://arxiv.org/pdf/2610.35488) (all snippet-level)

### Inferences
- For SDD comparison: after the base feature, apply 1–3 scripted change requests (including one that touches an existing requirement). Measure follow-up hidden-test pass rate, **regression rate** (earlier hidden tests that newly fail), follow-up cost, and whether specs were updated. This is probably the metric that best captures SDD's claimed benefit, since specs exist to make change safer.

### Gaps
- No study I found compares SDD and non-SDD workflows on evolvability directly.

## LLM-as-judge for code and spec quality

### Takeaway
LLM judges are useful for dimensions without an oracle, such as spec clarity and the relevance of clarification questions. They are unreliable for judging code *correctness* and are biased by surface features. Use them only with rubrics, pairwise or blinded comparison with order swapping, multiple judges, and calibration against a human-labeled subset. Never use them as the primary metric.

### Cited Findings
- On MT-Bench/Chatbot Arena, GPT-4 as a judge reached over 80% agreement with human preferences, about the human–human level. The paper identifies position, verbosity and self-enhancement biases and limited reasoning — [Zheng et al., NeurIPS 2023](https://arxiv.org/abs/2306.05685)
- With newer judges, style bias dominated (0.76–0.92) while position bias was negligible (≤0.04) (snippet-level) — [arXiv 2604.23178](https://arxiv.org/html/2604.23178)
- Code-specific biases: superficial changes (naming, comments, formatting) can lead judges to classify incorrect code as correct, and generating test cases before scoring did not remove this — [Don't Judge Code by Its Cover, arXiv 2505.16222](https://arxiv.org/abs/2505.16222)
- Across eight LLMs judging 1,405 Java methods and 1,281 Python functions, even the best judge frequently misjudged correctness — [Crupi et al., arXiv 2507.16587](https://arxiv.org/html/2507.16587v1)
- In SE pairwise judging, innocuous prompt wording induced large, asymmetric biases, and some models failed to emit structured verdicts. The authors recommend reporting bias sensitivity and answer rate alongside accuracy — [Bias in the Loop, arXiv 2604.16790](https://arxiv.org/abs/2604.16790)
- Across 21 judge models, high test–retest reliability often masked severe position bias ("reliability without validity") — [arXiv 2606.19544](https://arxiv.org/pdf/2606.19544)
- Agreeableness bias in judges, with mitigation proposals — [arXiv 2510.11822](https://arxiv.org/pdf/2510.11822)

### Inferences
- Best practice for this project: analytic rubrics with 1–5 anchored levels per criterion (for example ISO 29148 characteristics for specs); pairwise A/B with both orders and a tie option; ≥2 judges from different model families, avoiding the family that generated the artifact; blinding of workflow identity; and reported agreement with a human-labelled calibration set of 20–30 items (Cohen's κ/Krippendorff's α).

### Gaps
- I found no study of LLM-as-judge validity specifically for *requirements/spec* quality.

## Developer-experience frameworks (SPACE, DORA, DevEx)

### Takeaway
SPACE and DevEx warn against any single productivity metric and recommend combining system data with perception data. DORA 2025 finds that AI raises throughput but still harms stability. Together these argue for pairing speed/cost metrics with stability metrics (regressions, rework) in any comparison.

### Cited Findings
- SPACE (Forsgren, Storey et al., 2021) has five dimensions: Satisfaction and well-being, Performance, Activity, Communication and collaboration, Efficiency and flow. It rejects the myth of a single universal productivity metric — [ACM Queue](https://queue.acm.org/detail.cfm?id=3454124); [CACM](https://cacm.acm.org/practice/the-space-of-developer-productivity)
- DevEx (Noda, Storey, Forsgren, Greiler) has three dimensions: feedback loops, cognitive load and flow state. It combines developer perceptions with system data — [ACM Queue](https://queue.acm.org/detail.cfm?id=3595878); [InfoQ](https://www.infoq.com/articles/devex-metrics-framework)
- DORA 2025 (about 5,000 respondents): about 90% use AI at work. AI adoption now correlates positively with delivery throughput but still with instability. About 30% report little or no trust in AI-generated code. AI acts as an "amplifier" of existing strengths and dysfunctions, and loosely coupled architectures with fast feedback benefit more — [DORA 2025 report](https://dora.dev/dora-report-2025/); [Google blog](https://blog.google/technology/developers/dora-report-2025/); [InfoQ](https://infoq.com/news/2026/03/ai-dora-report/)
- METR's perception gap (developers believed AI sped them up when it slowed them by 19%) shows that self-reports alone are unreliable — [METR](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)

### Inferences
- Map onto agent experiments: DORA's stability → regression rate and rework; throughput → wall-clock time and cost per successful task; DevEx cognitive load → spec length and readability and the number of human interventions; SPACE satisfaction → an optional short post-task survey when humans take part.

### Gaps
- None of these frameworks has been validated for fully autonomous agent runs. They target human teams.

## Recommendation: primary and secondary metrics

### Takeaway
**Primary metric:** the hidden end-to-end acceptance-test pass rate across a base feature *plus* scripted follow-up change requests, reported as mean (pass@1) and pass^k over n ≥ 3–5 independent runs. **Secondary metrics (small set):** (1) regression rate on follow-up changes; (2) cost per successful task (tokens/$ and wall-clock time, all phases); (3) human interventions per task; (4) mutation score of the agent's own tests; (5) requirement-traceability coverage plus spec smell density; (6) a hygiene bundle: type errors, lint per kLOC, duplication %, exploit- or majority-confirmed security findings.

### Cited Findings
- Weak or visible tests inflate results (UTBoost; Wang et al.), so the primary metric must use strong, hidden tests — [UTBoost](https://arxiv.org/abs/2506.09289); [Wang et al.](https://arxiv.org/abs/2503.15223)
- Consistency (pass^k) diverges sharply from average success — [τ-bench](https://arxiv.org/pdf/2406.12045)
- Agent-produced history lowers later success, mainly through inherited test failures, so evaluating a single feature misses this cost — [arXiv 2610.14768](https://arxiv.org/abs/2610.14768); [SWE-CI](https://arxiv.org/pdf/2603.03823)
- Coverage is a poor proxy, and mutation score is stricter — [MutGen](https://arxiv.org/html/2506.02954v6)
- Single metrics mislead, and speed must be paired with stability — [SPACE](https://queue.acm.org/detail.cfm?id=3454124); [DORA 2025](https://dora.dev/dora-report-2025/)
- LLM judges are biased on code correctness, so they are not used for the primary metric — [arXiv 2505.16222](https://arxiv.org/abs/2505.16222)

### Inferences
- Reasons: the primary metric is objective, automatable, independent of the architecture each workflow chooses, and directly tied to user value. Including follow-ups captures SDD's main claim (safer evolution). pass^k captures its predictability claim. The secondary metrics cover cost (does SDD's overhead pay off?), human burden (SDD adds approval gates), and the quality of the artifacts SDD introduces (specs, tests).
- Use LLM-as-judge only for spec clarity and clarification relevance, with the safeguards above, and report it as exploratory.

### Gaps
- No published controlled comparison of SDD workflows using this metric set exists that I could find. The recommendation is a synthesis, not an established standard.
