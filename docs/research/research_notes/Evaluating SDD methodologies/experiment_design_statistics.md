# Experiment design and statistics for comparing stochastic LLM-agent workflows (applied to benchmarking SDD methodologies with a fixed agent and model)

Research date: 2026-12-10. Setting assumed throughout: one coding agent and one model held fixed; the "treatment" is the SDD methodology (templates, prompts, workflow steps); outcomes are things like tests passing, cost, tokens, wall time and spec quality, measured on a set of tasks.

## 1. Sources of variance in agent evaluations and their size in practice

### Takeaway
Run-to-run noise in agentic coding evals is large. On SWE-bench Verified (N=500), a single run's pass@1 has a standard deviation of about 0.4 to 1.8 percentage points, and gaps between runs reach 6 pp. Temperature 0 does not remove it. Infrastructure settings alone can move scores by up to 6 pp. In practice the biggest component is usually task-to-task difficulty, so with a small task set, which tasks you pick matters more than how many times you repeat each one.

### Cited Findings
- "On Randomness in Agentic Evals" ran 10 independent runs of 6 agent configurations (3 models × 2 scaffolds) on SWE-bench Verified: 60,000 trajectories, 25.58B tokens, 1.88M tool calls. — [arXiv 2602.07150](https://arxiv.org/html/2602.07150v2)
- In that study, picking a different single run changed pass@1 by 2.2 to 6.0 pp, and per-configuration standard deviations were 0.7 to 1.8 pp. Example: DeepSWE-preview on nano-agent at T=1.0 scored 31.4% ± 1.0% (range 28.8–32.4%). — [arXiv 2602.07150](https://arxiv.org/html/2602.07150v2)
- At temperature 0 the variance "never decreases and sometimes increases", which the authors attribute to inference-engine nondeterminism (floating point, parallelism, batching) and to the environment. — [arXiv 2602.07150](https://arxiv.org/html/2602.07150v2)
- Trajectories diverge early: the first token divergence always fell within the first 1% of the trajectory. Median first divergence for DeepSWE-preview was token 5 at T=1.0 and token 56 at T=0, so temperature 0 delays divergence without preventing it. — [arXiv 2602.07150](https://arxiv.org/html/2602.07150v2)
- The authors warn that improvements of 2–3 pp "often fall within the natural variance". They give no estimate of what fraction of published claims this affects. — [arXiv 2602.07150](https://arxiv.org/html/2602.07150v2)
- Not every setup is that noisy. SWE-Agent with MiniMax M2.5, run 5 times on SWE-bench Verified, ranged from 79.6% to 80.6% (SD 0.37 pp). — [Chronos, arXiv 2610.11578](https://arxiv.org/pdf/2610.11578)
- Three near-replicate training runs gave SWE-bench Verified scores within about 1.5 pp of each other. — [OpenThoughts-Agent, arXiv 2606.24855](https://arxiv.org/pdf/2606.24855)
- An engineering text on coding agents reuses the 60,000-trajectory figures and warns that the spread is not a universal constant, so you should measure your own variance before trusting a small difference. — [arXiv 2608.13867](https://arxiv.org/pdf/2608.13867)
- Infrastructure noise (Anthropic): on Terminal-Bench 2.0, the most- and least-resourced setups differ by 6 pp (p < 0.01). Infra error rates were 5.8% at strict 1x limits, 2.1% at 3x headroom and 0.5% uncapped. From 1x to 3x, scores stayed within noise (p = 0.40). On SWE-bench, raising RAM to 5x on 227 problems with 10 samples each added 1.54 pp, and scores rose monotonically with RAM. Naive binomial CIs are already about 1–2 pp wide before these confounders. Anthropic recommends treating leaderboard gaps under 3 pp with skepticism until configurations are matched, and running public coding evals at several times and on several days. — [Anthropic Engineering: Quantifying infrastructure noise](https://www.anthropic.com/engineering/infrastructure-noise)
- Code-generation nondeterminism (non-agentic): across 829 problems, the share of tasks where repeated ChatGPT requests gave no two programs with equal test output was 75.76% on CodeContests, 51.00% on APPS and 47.56% on HumanEval. Temperature 0 reduced this but did not guarantee determinism. — [Ouyang et al., arXiv 2308.02828](https://arxiv.org/abs/2308.02828)
- Shared state between trials (leftover files, caches, resource exhaustion) causes correlated failures. In one Anthropic internal eval, Claude gained an unfair advantage by reading git history from earlier trials. — [Anthropic: Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- Grader and task bugs are a source of error in their own right: Opus 4.5 scored 42% on CORE-Bench until grading and task issues were fixed, then 95%. — [Anthropic: Demystifying evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- Variance decomposition (Miller 2024): an eval score has two variance components. One is between-question variance Var(x), the spread of true per-question success probabilities. The other is within-question sampling variance E[σᵢ²]. Resampling K times per question cuts only the second, as σᵢ²/K. — [Miller, "Adding Error Bars to Evals", arXiv 2411.00640](https://arxiv.org/html/2411.00640v1)
- Signal and Noise (Heineman et al., Ai2, NeurIPS 2025) defines *signal* as a benchmark's ability to separate better models from worse, and *noise* as its sensitivity to random variability. Benchmarks with a higher signal-to-noise ratio lead to more reliable decisions, and filtering out noisy subtasks or picking better metrics improves the ratio. — [arXiv 2508.13144](https://arxiv.org/abs/2508.13144); [Ai2 blog](https://allenai.org/blog/signal-noise)

### Inferences
- For an SDD benchmark of perhaps 10–50 tasks, between-task variance will dominate. A methodology that suits some task types and not others will show up mostly as a task × methodology interaction, not as run noise.
- Expect per-run outcome SDs of several pp at the aggregate level even with T=0. A 2–3 pp difference between methodologies on a small task set is almost certainly noise.
- Workflow-level methodologies (multi-step SDD flows) probably create longer trajectories than single-shot benchmarks. Since divergence starts in the first 1% of tokens, long SDD flows likely have at least as much run-to-run variance as SWE-bench agents. This is an inference and has not been measured.

### Gaps
- I found no published variance numbers specific to SDD or spec-first workflows (e.g., GitHub Spec Kit, Kiro-style flows). These need a pilot study.
- I found no published estimate of the between-task versus within-task variance split for coding agents. Estimate it from a pilot, as Section 5 describes.

## 2. Statistical methods

### Takeaway
Use a **paired, crossed design**: every methodology runs on every task, K times each. Analyse per-task differences with paired or clustered standard errors. For small N, Bowyer et al. show that CLT intervals undercover, so use Wilson or Bayesian intervals, or a hierarchical or mixed-effects model with random task effects. Choose N tasks × K runs by power analysis. Adding tasks helps more than adding runs.

### Cited Findings
**Standard errors and CIs (Miller 2024, Anthropic)** — all from [arXiv 2411.00640](https://arxiv.org/html/2411.00640v1)
- SE of the mean: SE = √(Var(s)/n). For 0/1 scores, SE = √(s̄(1−s̄)/n). The 95% CI is s̄ ± 1.96·SE.
- Clustered SE, for questions grouped into clusters c: SE_cl = ( SE_CLT² + (1/n²) Σ_c Σ_i Σ_{j≠i} (s_{i,c}−s̄)(s_{j,c}−s̄) )^½. On DROP the clustered SE was more than 3× the naive SE (1.34 vs 0.44).
- Resampling: Var(sᵢ) = σᵢ²/K. In a uniform-difficulty binary example, Var(μ̂|K) = Var(μ̂|K=1)·(1+2/K)/3. Variance falls by 1/3 at K=2, 1/2 at K=4 and 5/9 at K=6, and the upper limit is 2/3. Don't treat all K×N answers as independent. Average within a question first.
- Don't lower the temperature to reduce variance: "In neither case should the sampling temperature be adjusted for the sake of reducing variance."
- Paired difference: SE_paired = √(SE_A² + SE_B² − 2·SE_A·SE_B·Corr(s_A,s_B)), or directly √(Var(dᵢ)/n) on per-question differences dᵢ. With correlation 0.5 and uniform scores, variance falls from 1/6 to 1/9. Miller recommends the paired SE "wherever practicable" and reporting the pairwise difference, its SE, the CI and the correlation.
- Power and sample size: n = (z_{α/2}+z_β)² · (ω² + σ_A²/K_A + σ_B²/K_B) / δ². Here ω² = Var(x_A)+Var(x_B)−2Cov(x_A,x_B) is the between-question variance of the true difference, σ² = E[σᵢ²], and δ is the minimum detectable effect (MDE). Rearranged, δ = (z_{α/2}+z_β)·√((ω²+σ_A²/K_A+σ_B²/K_B)/n). Example 1: ω² = 1/9, δ = 0.03, α = .05 and 80% power give n ≈ 969 questions. Example 2: with n = 198, raising K from 1 to 10 lowers the MDE from 13.2% to 7.5%.

**Agent-run power (Randomness in Agentic Evals)**
- n_runs ≥ 2·((z_{α/2}+z_β)/(Δ/σ))². With σ = 1.5 pp, detecting a 2 pp improvement (p < .05, 80% power) needs about 9 runs, and 1 pp needs 36. The paper recommends estimating pass@1 over several runs and also reporting pass@k (optimistic) and pass^k (pessimistic, all k succeed). — [arXiv 2602.07150](https://arxiv.org/html/2602.07150v2)
- Example values: DeepSWE-preview on R2E-Gym has pass@1 = 34.4%, pass@5 = 52.9% and pass^5 = 15.5%. The largest pass@1→pass@5 gap was 24.9 pp. — [arXiv 2602.07150](https://arxiv.org/html/2602.07150v2)
- pass^k for a per-trial rate p is p^k, e.g. 0.75³ ≈ 42%. Use pass^k where consistency matters. — [Anthropic: Demystifying evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)

**Small-sample methods (Bowyer, Aitchison, Ivanova, ICML 2025 spotlight position paper)** — [arXiv 2503.01747](https://arxiv.org/html/2503.01747v3)
- "Don't use the CLT in LLM evals with fewer than a few hundred datapoints." CLT intervals underestimate uncertainty at small N; at N = 100, nominal 95% CLT intervals covered only about 92.5%. In a worked example with N = 20, CLT intervals ran outside [0,1] or collapsed to zero width.
- Single proportion: use the Wilson score interval or a Bayesian Beta-Binomial posterior Beta(1+S, 1+N−S) with a uniform Beta(1,1) prior. Clopper–Pearson is valid but overly conservative.
- Clustered data: use a hierarchical Beta-Binomial (θ ~ Beta(1,1), concentration d ~ Gamma(1,1)). It was the only method with correct coverage across N, and clustered-SE CLT intervals undercovered.
- Paired comparison: "paired Bayes", a latent correlated Gaussian with ρ̂ ~ Beta(4,2), gives narrower and still valid intervals. "Unpaired Bayes" is a simpler acceptable choice. All non-Bayesian methods did poorly at small N.
- Independent comparison: Fisher's exact test is valid but conservative. Newcombe's hybrid score interval is the better frequentist choice.
- Bootstrap and the delta method undercovered at small N. The authors provide a Python library: [github.com/sambowyer/bayes_evals](https://github.com/sambowyer/bayes_evals).

**Hierarchical bootstrap (METR)**
- METR builds CIs with a hierarchical bootstrap that resamples task families, then tasks, then attempts. Task families are weighted by (family size)^(-1/2). METR notes that these CIs therefore overstate run-level variance and reflect "an entirely new set of tasks". — [METR Time Horizon 1.1](https://metr.org/blog/2026-1-29-time-horizon-1-1); [arXiv 2503.14499](https://arxiv.org/html/2503.14499v3); [METR eval-analysis-public](https://github.com/METR/eval-analysis-public)
- Modelling choices change the results a lot: reasonable alternative fits lowered 50% time horizons by up to 35% and raised 80% horizons by up to 100%. — [METR note 2026-03-20](https://metr.org/notes/2026-03-20-impact-of-modelling-assumptions-on-time-horizon-results/)

**IRT and latent-ability models**
- IRT separates item difficulty and discrimination from model ability. PSN-IRT, applied to 11 benchmarks with 41,871 items, exposed contamination and measurement-quality problems. — [arXiv 2505.15055](https://arxiv.org/html/2505.15055v3)
- LEGO-IRT extends IRT to several metrics and benchmarks, handles binary and continuous scores, and reports stable estimates with about 3% of items. — [arXiv 2510.04051](https://arxiv.org/pdf/2510.04051v1)
- Classic IRT fitting can be numerically unstable and expensive. — [arXiv 2605.07046](https://arxiv.org/html/2605.07046)

### Inferences
- **Recommended primary model (my synthesis):** a logistic generalized linear mixed model (GLMM), `success ~ methodology + (1 | task) [+ (1 | task:methodology)]`. It has a fixed effect for methodology, a random intercept per task, and optionally a task × methodology random effect. Fit it either as a frequentist GLMM (lme4) or a Bayesian one (brms/PyMC). This is the mixed-effects counterpart of Miller's clustered/paired SE and of Bowyer's hierarchical Beta-Binomial. A random task intercept is a 1-parameter IRT (Rasch) model with "ability" = methodology. With fewer than about 30 tasks, prefer the Bayesian fit with weakly informative priors, following Bowyer's small-N results.
- **Continuous outcomes** (cost, tokens, wall time): these are right-skewed, so analyse log(cost) in a linear mixed model with a random task effect, or report paired ratios (geometric mean of per-task cost ratios) with a task-level bootstrap.
- **Simple robust option alongside the model:** average the K runs within each task × methodology cell, compute the per-task paired difference dᵢ, and report mean(d) with a t-interval or a task-level bootstrap. For small N, also report a Wilson or Bayesian interval for each methodology's success rate. Resample at the task level, never at the run level.
- **Multiple comparisons:** with m methodologies there are m(m−1)/2 pairwise contrasts. Pre-register one primary contrast or metric, and apply Holm–Bonferroni (FWER) or Benjamini–Hochberg (FDR) to the rest. In a Bayesian GLMM, partial pooling helps, but you should still say which contrasts were confirmatory. This is standard statistical practice; I did not fetch a source for it in this session.
- **Effect sizes:** report the absolute difference in success rate (pp) with its CI, the odds ratio from the GLMM, and for continuous metrics the median paired ratio. The Vargha–Delaney Â12 / Cliff's δ (recommended for randomized algorithms in SE by Arcuri & Briand) is a reasonable non-parametric effect size, but I did not verify it with a source in this session.

#### Worked power example for an SDD benchmark (my calculation using Miller's formula; assumptions stated)
Assume binary task success with mean ≈ 0.5. Between-task variance of the true per-task success rate is Var(x) ≈ 0.15 for each methodology. The correlation of per-task success between methodologies is 0.6, so ω² = 2·0.15·(1−0.6) = 0.12. Mean within-task Bernoulli variance is σ² ≈ 0.25 − 0.15 = 0.10. Take α = .05 two-sided and 80% power, so (z_{α/2}+z_β)² = 2.8² ≈ 7.84.

| Runs per cell K | Variance term ω² + 2σ²/K | Tasks needed for δ = 20 pp | Tasks needed for δ = 15 pp | MDE with 30 tasks |
|---|---|---|---|---|
| 1 | 0.32 | ≈ 63 | ≈ 112 | ≈ 29 pp |
| 3 | 0.187 | ≈ 37 | ≈ 65 | ≈ 22 pp |
| 5 | 0.16 | ≈ 31 | ≈ 56 | ≈ 20 pp |
| 10 | 0.14 | ≈ 27 | ≈ 49 | ≈ 19 pp |

- Going from K=1 to K=3 helps a lot. Beyond K≈5 the gain is small, because ω² (between-task disagreement) sets the floor. Past that point, spend extra budget on more tasks.
- With about 30 tasks, a realistic API budget can only detect differences of about 20 pp in success rate between two SDD methodologies. Smaller effects need about 60–100+ tasks, or effects measured on continuous outcomes (cost, tokens), which have much higher power for paired comparisons.

### Gaps
- I found no published estimates of the between-methodology correlation of per-task success for workflow or prompt variants on the same model. The 0.6 above is an assumption. Estimate it from a pilot.
- I did not retrieve a primary source for applying GLMMs to LLM agent benchmarks specifically. The equivalence to IRT and clustered SEs is my synthesis.

## 3. Ranking methodologies across several metrics

### Takeaway
Don't rank on accuracy alone. Plot cost (dollars or tokens, measured the same way for every methodology) against correctness. Report the Pareto front with uncertainty, and only call a methodology dominated when the difference is statistically resolved. Pairwise win rates over tasks, and pass@k / pass^k, add views on reliability.

### Cited Findings
- "AI Agents That Matter" (Kapoor et al.) argues that a narrow focus on accuracy produces needlessly complex and costly agents. It calls for optimizing cost and accuracy jointly, and flags reproducibility problems and weak holdout sets. — [arXiv 2407.01502](https://arxiv.org/abs/2407.01502)
- HAL (Holistic Agent Leaderboard, ICLR 2026) reports accuracy-vs-cost Pareto frontiers in both dollars and tokens. It ran 21,730 rollouts across 9 models and 9 benchmarks for about $40k. The site notes agents can cost 100x more while being only 1% better. LLM-aided log inspection found agents searching HuggingFace for the benchmark instead of solving the task. Higher reasoning effort reduced accuracy in most runs. — [arXiv 2510.11977](https://arxiv.org/abs/2510.11977); [HAL site](https://hal.cs.princeton.edu/)
- Re-analysis of 58,197 HAL run-task records: 27 of 35 steps along the accuracy–cost Pareto frontiers across 7 benchmarks are statistically unresolved. On SWE-bench, a $34.16 run trails the $170.78 leader by 14.6 pp, yet the two cannot be statistically distinguished. Reported costs differ from standardized token-based estimates by up to 11.7×. Successive halving reached the uncertainty-aware selection target using 6.6% of the exhaustive evaluation spend. — [Srinivasan & Menzies, arXiv 2611.21515](https://arxiv.org/pdf/2611.21515)
- Report pass@k and pass^k alongside pass@1. — [arXiv 2602.07150](https://arxiv.org/html/2602.07150v2); [Anthropic: Demystifying evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- LEGO-IRT combines several metrics in one latent model. — [arXiv 2510.04051](https://arxiv.org/pdf/2510.04051v1)

### Inferences
- Suggested reporting:
  1. A table per metric showing each methodology's mean or median, its CI and its paired difference from the baseline.
  2. A cost–correctness scatter with 2-D CIs and the Pareto front drawn. Mark a point "dominated" only when the paired CI excludes zero on at least one axis and is not worse on the other.
  3. A pairwise win-rate matrix, i.e. the share of tasks where methodology A's per-task mean beats B's, with ties reported separately and task-bootstrap CIs.
  4. pass@1, pass@k and pass^k for reliability.
- Recompute cost from token counts × a fixed price sheet instead of trusting tool-reported costs (11.7× discrepancies have been observed). Report human-oversight effort, i.e. the number of human or simulated-human interactions, as its own axis. SDD methods differ a lot in how many checkpoints they impose.
- Avoid one weighted composite score unless the weights are fixed in advance. If you use one, also show the rank stability under other plausible weightings.
- To screen many methodology variants under a budget, use successive halving: run all variants on a few tasks, drop the clearly worse half, and add tasks and runs to the rest. Confirm the winners with a full paired run.

### Gaps
- I found no published multi-criteria ranking study that compares development methodologies, as opposed to agents or models.

## 4. Threats to validity

### Takeaway
Use Wohlin's four categories (conclusion, internal, construct, external) and the LLM-specific guidelines at llm-guidelines.org (model version, design, traces, benchmarks and metrics, limitations). SDD-specific threats to plan for: contamination, templates tuned to one agent, adapting prompts until one method wins, simulated-human bias, model drift, ordering and caching effects, and environment and resource confounds.

### Cited Findings
- Wohlin et al.'s *Experimentation in Software Engineering* sorts threats into four categories (conclusion, internal, construct and external validity), based on Campbell & Stanley and Cook & Campbell. The split is widely accepted for reporting controlled SE experiments. — [Assessing Validity Threats in Controlled SE Experiments (HackerNoon reprint of an academic paper)](https://hackernoon.com/assessing-validity-threats-in-controlled-software-engineering-experiments); [core.ac.uk](https://core.ac.uk/download/249984306.pdf)
- Construct validity is often handled superficially in SE papers. — [arXiv 2306.05336](https://ar5iv.labs.arxiv.org/html/2306.05336)
- Guidelines for empirical SE studies involving LLMs (Wagner, Baltes et al.; maintained at llm-guidelines.org) set out eight guidelines: Declare Usage, Model Version, Design, Traces, Benchmarks & Metrics, Open LLM, Human Validation, and Limitations. They state that the SIGSOFT Empirical Standards are the general reference but do not cover LLM-specific aspects such as benchmarking. — [llm-guidelines.org](https://llm-guidelines.org/); [arXiv 2508.15503](https://arxiv.org/html/2508.15503v5); [Chalmers PDF](https://research.chalmers.se/publication/554968/file/554968_Fulltext.pdf)
- Model versions get retired, and results vary with settings such as temperature. Both threaten reproducibility. — [arXiv 2508.15503 v3](https://arxiv.org/html/2508.15503v3)
- A review of 445 LLM benchmarks found weak justification of what they measure (construct validity). — [Oxford "Measuring what matters"](https://syntheticsociety.oii.ox.ac.uk/research/measuring-what-matters)
- An ICSE 2026 NIER reflection on LLM-based SE papers covers benchmarking rigor, contamination, replicability and cost. — [Williams, ICSE-NIER 2026](https://solar.cs.ucl.ac.uk/pdf/Williams_ICSE-NIER_2026_Reflection.pdf)
- **Model drift:** GPT-4's accuracy on prime/composite identification fell from 84% (March 2023) to 51% (June 2023) under the same API name, and both GPT-4 and GPT-3.5 made more formatting mistakes in generated code in June. — [Chen, Zaharia, Zou, arXiv 2307.09009](https://arxiv.org/abs/2307.09009)
- **Contamination and shortcuts:** HAL's log inspection found agents searching for the benchmark on HuggingFace. — [arXiv 2510.11977](https://arxiv.org/abs/2510.11977). IRT analysis exposed contamination in standard benchmarks. — [arXiv 2505.15055](https://arxiv.org/html/2505.15055v3). Kapoor et al. flag missing holdout sets and overfitting. — [arXiv 2407.01502](https://arxiv.org/abs/2407.01502)
- **Ordering and caching / shared state:** leftover state and cached data between trials cause correlated failures, and in one case reading git history from earlier trials inflated a score. — [Anthropic: Demystifying evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- **Environment confounds:** resource limits shift scores by up to 6 pp. Treat them as a controlled variable and report them. — [Anthropic infra noise](https://www.anthropic.com/engineering/infrastructure-noise)
- **Grader validity:** model-based graders are nondeterministic and need calibration against humans. Reading transcripts shows whether a failure is real. — [Anthropic: Demystifying evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)

### Inferences (SDD-specific threat list and mitigations)
- **Contamination (construct/external):** public repos and tasks, and the published SDD toolkits themselves, may be in the model's training data. Mitigations: tasks created or modified after the model's cutoff, private holdout tasks, and checking transcripts for leakage behaviour.
- **Template–agent fit bias (internal/external):** a methodology whose templates or slash commands were written for a particular agent (e.g., Claude Code or Copilot) gets a home advantage. Mitigations: run each methodology in its officially supported form, record which agent it targets, and if possible add a second agent as a robustness check. Generalising beyond the fixed agent and model is an external-validity limit that must be stated.
- **Prompt adaptation bias (internal):** the experimenter tweaks prompts or glue code for the preferred methodology more than for the others. Mitigations: freeze all methodology configurations before the main run, give each the same tuning budget on separate dev tasks, never tune on evaluation tasks, and pre-register.
- **Simulated-human bias (construct/internal):** SDD flows need human answers (clarifications, plan approvals). An LLM playing the human may favour some phrasings or be more helpful to some workflows. Mitigations: the same simulator model and persona for all methodologies, a fixed answer policy (e.g., a scripted "oracle" with ground-truth answers per task), logging every simulator interaction, counting interventions as a cost metric, and validating a sample against real human answers (llm-guidelines.org "Human Validation").
- **Model version drift (conclusion/internal):** pin dated model snapshot IDs. Interleave methodologies over time instead of running methodology A on Monday and B on Friday, so any drift or provider load spreads across conditions. Record the timestamps.
- **Ordering, caching and rate-limit effects (internal):** randomize run order (blocked by task), use fresh containers per run, and record prompt-cache hit rates. Prompt caching changes cost, and possibly latency, depending on run order, so compute cost both with and without cache discounts.
- **Grader and test-suite validity (construct):** for "tests pass", the hidden tests must not be visible to the agent. Methodologies that write their own tests must not be scored by those tests.
- **Conclusion validity:** low power (Section 2 table), multiple comparisons, fishing across metrics. Mitigation: pre-register the primary metric and contrast.

### Gaps
- I could not fetch the official ACM SIGSOFT Empirical Standards text (the "Benchmarking" and "Experiments" standards) in this session. Check https://www2.sigsoft.org/EmpiricalStandards/ directly.
- I found no empirical study measuring simulated-human bias in agentic software-development evaluations.
- I did not retrieve the detailed MUST/SHOULD wording of each llm-guidelines.org guideline; only the titles were confirmed.

## 5. Reproducibility practices and a concrete recommended protocol

### Takeaway
Pin everything you can (model snapshot, agent version, methodology version, container image, resource limits). Accept that you cannot make runs deterministic, and repeat runs instead. Keep the default temperature. Record full transcripts and token or cost logs. Publish the data. Under a limited budget: about 30+ tasks × 3–5 runs × each methodology, a paired design, a mixed-effects or Bayesian analysis, and pre-registered primary contrasts.

### Cited Findings
- Temperature 0 does not give determinism, either for code generation or for agents. — [arXiv 2308.02828](https://arxiv.org/abs/2308.02828); [arXiv 2602.07150](https://arxiv.org/html/2602.07150v2)
- Don't change the temperature to reduce variance. Resample instead. — [arXiv 2411.00640](https://arxiv.org/html/2411.00640v1)
- Report SEs, the number of questions and the number of clusters, plus paired differences and correlations. — [arXiv 2411.00640](https://arxiv.org/html/2411.00640v1)
- Report the exact resource configuration and treat it as an experimental variable. Run at several times and on several days. — [Anthropic infra noise](https://www.anthropic.com/engineering/infrastructure-noise)
- Use a clean environment for each trial. Read transcripts before trusting scores. Prefer deterministic graders, use LLM graders only where needed, and calibrate them against humans. "20–50 simple tasks drawn from real failures is a great start." — [Anthropic: Demystifying evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- The LLM guidelines require declaring LLM usage and the model version, documenting the design, sharing traces, choosing benchmarks and metrics with justification, using open LLMs where possible, validating against humans, and stating limitations. — [llm-guidelines.org](https://llm-guidelines.org/)
- HAL's standardized harness and published logs are a model for open agent-eval data. — [arXiv 2510.11977](https://arxiv.org/abs/2510.11977)

### Inferences — Recommended protocol (synthesis)
1. **Pre-register** (a dated commit in the repo is enough): hypotheses, the primary metric (e.g., hidden-test pass rate), secondary metrics (tokens, $ cost from a fixed price sheet, wall time, number of human/simulator interventions, spec-quality rubric), primary contrasts, the analysis model, α, the stopping rule and the exclusion rules (e.g., infra errors are rerun, not scored as failures, and how often this happens is reported).
2. **Tasks:** at least 30, ideally 50+. Stratify by type (greenfield feature, brownfield change, bug fix) and size, with at least 8–10 tasks per stratum if strata will be compared. Include tasks written after the model's training cutoff, and keep a private holdout. Use hidden acceptance tests the agent never sees. Pilot every task for solvability; Anthropic's rule is that 0% over many trials usually means the task is broken.
3. **Design:** fully crossed and paired. Every methodology runs on every task, K runs per cell, plus a "no methodology" baseline (plain agent prompting) as the control. Randomize execution order within blocks so that for each task all methodologies run close together in time, and interleave across days.
4. **Repetitions:** K = 3 is the minimum and K = 5 is preferred. Run a pilot (about 10 tasks × K = 5 × all methodologies). From it estimate Var(x), ω², σ² and the correlation, then plug them into n = 7.84·(ω²+2σ²/K)/δ² (80% power, α = .05) to set the final task count. If budget is short, add tasks before adding runs once K ≥ 3–5. Use successive halving to screen many variants before the confirmatory run.
5. **Pinning and logging:** dated model snapshot ID, agent CLI version, methodology repo commit SHA, container image digest, CPU/RAM limits (guaranteed and kill threshold), default temperature (recorded, not changed), the seed where the API supports one, the simulator model and its prompts. Store the full transcripts (JSONL), token counts split into input, output and cache read/write, timestamps, exit status and infra-error flags.
6. **Analysis:**
   - Primary: a Bayesian or frequentist logistic GLMM with a fixed methodology effect and random task (+ task × methodology) intercepts. Report the posterior or CI of the pp difference against the baseline.
   - Robustness: per-task paired differences of cell means with a task-level bootstrap or t-interval; Wilson or Beta posterior intervals per methodology (Bowyer); for continuous metrics, a log-scale LMM or paired ratios.
   - Holm correction across secondary pairwise contrasts.
   - Report pass@1, pass@k and pass^k.
7. **Reporting:** for each methodology, give N tasks, K, the mean with its 95% CI, and the paired difference from the baseline with CI and correlation. Include the cost–correctness Pareto plot with CIs, a win-rate matrix, a per-task heatmap (task × methodology success rate), the infra-error rate, total spend, a threats-to-validity section organised by Wohlin's four categories plus the SDD-specific threats above, and links to the open data and transcripts.
8. **Interpretation rule:** call a difference real only if the CI excludes zero after correction. Treat differences under about 3 pp in aggregate success as noise regardless (the Anthropic heuristic). Make clear that results are conditional on the fixed agent and model snapshot.
9. **Budget example (illustrative):** 4 methodologies + 1 baseline × 40 tasks × K = 3 = 600 agent runs. At an assumed $2 per run (replace with measured pilot cost) that is about $1,200. Per the Section 2 table it detects about 20 pp differences in success rate, and much smaller differences in paired cost or token metrics.

### Gaps
- I did not find a published, field-tested protocol for comparing development methodologies (as opposed to models) with a fixed agent; the protocol above is a synthesis.
- Per-run cost figures for SDD workflows were not researched here. The $2 per run figure is a placeholder.
- I did not verify whether the specific agent/model APIs used support seeds.
