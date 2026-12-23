# Least-costly ways to run the benchmark

**Date:** 2026-12-13 · **Asked by:** the owner ("study alternatives that are the least costly") ·
**Feeds:** protocol §10 ([evaluation protocol, PR #9](https://github.com/HaythamBorchani/SDD/pull/9)) and the plan-billing decision (PR #10).

## Bottom line

1. **Build and test the whole harness for $0.** Use the fake agent and recorded transcripts already planned in
   `tech-stack.md`. No model call is needed until the first real smoke test.
2. **Run the Phase 2 pilot on your Claude Code plan, at no cost beyond the subscription.** The real limit is
   your usage allowance, which your own daily Claude use also draws on. Stage 0 measures how much of your weekly
   limit one run uses, and that number decides everything else.
3. **The cheapest way to change the model is Haiku 5.5 on the API.**
   - Phase 2 would cost about $45–270, against about $370 on Sonnet 5.5 and about $730 on Opus 5.5.
   - The catch is that results then describe Haiku, not the model you actually use.
   - This is your decision, not mine. I recommend it only as a cheap *screening* model, not for conclusions.
4. **Trim the grid where it costs no validity.**
   - Fold the A/A stage into the pilot.
   - Stop early when the answer is already clear.
   - Batch the few calls that can wait.

   Together this saves roughly 20–35% of episodes.
5. **A hosted open-weight model is the cheapest serious alternative to Claude** (added after the owner asked
   why open models were dismissed; see [Open-weight models](#open-weight-models)).
   - DeepSeek V4 Pro on DeepSeek's own API costs about $0.55–1.10 per episode, so Phase 2 would cost about
     $80–160. On Vals.ai's SWE-bench Verified run (1 September 2026), it scores 96.4% against Claude Opus 5's 97.0%.
   - DeepSeek offers an Anthropic-compatible endpoint, so Claude Code itself can run on it with no new adapter.
   - The cost in validity is the same as for Haiku: results describe that model.
   - Use it for screening and as a second-model robustness check (roadmap 4.2), not instead of your plan's model.
6. **Self-hosting a model doesn't beat your plan** (added 2026-12-16; see
   [Self-hosting a model](#self-hosting-a-model)).
   - This laptop can't run a useful model.
   - A rented Google Cloud GPU costs about as much as the DeepSeek API, for a weaker model and more work.
   - It is $0 only if Google's $300 new-account credit, or its TPU research programme, covers the GPU time.
7. **Apply for free credits** if you are attached to a research institution. Anthropic's AI for Science programme
   lists up to $20,000 in API credits and includes computer science.

## How this study was done

1. **Cost.** Every option is priced with the same formula:
   - tokens per episode × the provider's published price × number of episodes;
   - tokens per episode come from the planning estimate in [What one run costs](#what-one-run-costs);
   - episodes = Phase 2's 92 (44 baseline, 48 methodology runs at 1.4× tokens), plus a 30% margin.

   Prices were read on the providers' own pages on 2026-12-13: Anthropic's price sheet, DeepSeek's price page
   and the OpenCode Console catalogue. Plan limits come from Anthropic's help pages.
2. **Quality of other models.** One source: Vals.ai's SWE-bench Verified run (updated 2026-09-01). It was
   chosen because it runs every model in the same harness (mini-SWE-agent), unlike vendor-reported scores.
3. **Savings.** Savings that the formula doesn't give, such as early stopping or lower effort, are taken from
   the cited papers or marked as unmeasured.
4. **Verdicts.** Each option is judged against the benchmark's principles in `specs/mission.md`, mainly a fair
   comparison and hidden ground truth:
   - **Do:** it saves money without changing what is measured;
   - **Your call / screening:** it is cheaper, but the results then describe another model or setting;
   - **Reject:** it hides variance, breaks reproducibility or makes methods impossible to tell apart.

   The verdicts are judgement against those principles, not a numeric score.

**Limits.**
- **No measurements.** Nothing in this study was measured: all token counts are estimates, and the Claude
  estimate is reused for other models, which may use more or fewer tokens. The Stage 0 smoke test replaces
  the estimates.
- **One quality source, now frozen.** Only one leaderboard was usable: the Terminal-Bench and swebench.com
  pages need JavaScript and gave no data. Vals.ai stopped updating that benchmark in September 2026 because
  scores have saturated.
- **Issue-sized benchmark.** SWE-bench Verified measures fixing single issues. It doesn't predict performance
  on feature-sized, multi-phase SDD work.
- **Not every route was priced.** OpenRouter's pages showed no prices, so open models were priced only on
  DeepSeek's API and the OpenCode Console.
- **Promotions.** OpenCode Console's discounts (GLM 5.3 at 60% off, for example) are temporary, so their
  list prices are shown too.

## What one run costs

Planning estimate per episode, from protocol §10 (Stage 0 replaces it with measured numbers):
- about 3 M input tokens, of which 90% are cache reads;
- about 150 k output tokens;
- methodology arms use about 40% more than the baseline.

Prices are Anthropic's published API prices in US$ per million tokens.

| Agent model | Price (in / out / cache read) | Per baseline episode | Phase 2 (92 episodes, +30% margin) |
|-------------|-------------------------------|---------------------|------------------------------------|
| Opus 5.5 | 4 / 20 / 0.20 | ≈ $5.0 | ≈ $730 |
| Sonnet 5.5 | 2 / 10 / 0.10 | ≈ $2.5 | ≈ $370 |
| Haiku 5.5 | 0.10 / 0.50 up to 100 k-token prompts; 0.50 / 2.50 beyond | ≈ $0.30–1.90 | ≈ $45–270 |

Haiku's range is wide because its price rises fivefold once a request's prompt passes 100 k tokens. Long agent
sessions often do, and Stage 0 will show how often.

## The options, cheapest first

| # | Option | Saves | What it costs in validity | Verdict |
|---|--------|-------|---------------------------|---------|
| 1 | **Fake agent + recorded transcripts** for all harness development and tests | All model cost until the first smoke test | None: these runs are never scored | **Do** (already the rule) |
| 2 | **Your Claude Code plan** (PR #10) | 100% of token cost, within the plan's limits | None for the model you use. It competes with your own Claude use, and the five-hour and weekly limits stretch the pilot over days or weeks | **Do for the pilot** |
| 3 | **Fold the A/A stage into the pilot:** a 2-episode smoke test, then estimate rerun noise from the baseline's 3 runs per item | 18 of 92 episodes (≈ 20%) | Small. Rerun noise is estimated from baseline repeats rather than a separate A/A pair | **Do** |
| 4 | **Sequential stopping:** analyse after each block and stop an arm comparison once the posterior is decisive or clearly futile, with the rule pre-registered | Typically 20–40% of the confirmatory grid | None if the rule is fixed in advance | **Do in Phase 3** |
| 5 | **Successive halving** to drop dominated methods early (protocol Stage 2) | Up to about 90% of exhaustive spend in published re-analyses | Dropped arms get less precise estimates | **Do in Phase 3** |
| 6 | **Haiku 5.5 as the agent** | 60–95% versus Opus 5.5 | Results describe Haiku. Planning scaffolds help weaker models more, so effects may look larger than on the model you use | **Screening only**, then confirm on your plan's model |
| 7 | **Sonnet 5.5 as the agent** | About 50% versus Opus 5.5 | Results describe Sonnet. The vendor benchmark (Uvik) also used a Sonnet model, which helps comparison | Your call (model choice is yours) |
| 8 | **Lower Claude Code effort** (low or medium) | Tokens, likely 20–50% (unmeasured) | It changes the agent's behaviour equally for all arms; the conclusions are conditional on that effort | Possible, if fixed for every arm |
| 9 | **Smaller grid:** baseline + 1 method in Phase 2 instead of 2 | 33% of Phase 2 | The pilot then estimates only one method's variance and cost | Only if the plan's limits are very tight |
| 10 | **Batch API (50% off)** for calls that can wait: spec-clarity judges, report-time scoring | 50% of those calls, a small share of the total | None | **Do** when judges exist (Phase 3) |
| 11 | **Free research credits.** AI for Science lists up to $20,000 for researchers at research institutions, computer science included; the help article and the official rules differ on amount and eligibility. Anthropic's External Researcher Access programme ($1,000) targets AI safety topics, which this project is not | Up to the full API cost | None | **Apply if eligible** |
| 12 | **Reuse an SDD arm's spec across its repeats** (write the spec once, implement 3 times) | About 30% of each methodology episode | Hides spec-phase variance, a core part of what is compared | **Reject** for scoring |
| 13a | **Hosted open-weight model, paid API**: DeepSeek V4 Pro via DeepSeek's Anthropic-compatible endpoint (Claude Code unchanged), or GLM 5.3 / DeepSeek via OpenCode | 80–90% versus Opus 5.5 (Phase 2 ≈ $80–160) | Results describe that model. Prompts and code go to a provider in China (no task secrets are sent, since hidden tests stay on the host). Model aliases change, so the dated version must be pinned | **Do for screening** and as the second-model check; confirm conclusions on your plan's model |
| 13b | **Free tiers** (OpenCode's free models, OpenRouter `:free`) | All token cost | Rate-limited, offered "for a limited time", models can change without notice, and inputs may be used for training | **Reject** for scoring; acceptable for debugging the harness |
| 13c | **Local models** on this laptop (i7-1255U, 16 GB RAM, integrated GPU) | All token cost | The best single-GPU model doesn't fit; models that fit take about 4–8 hours per episode and are too weak for multi-phase work, so every arm would score near zero | **Reject** on this hardware |
| 13d | **Self-hosted model on a Google Cloud GPU** (Qwen 3.8 27B with vLLM) | Nothing versus the DeepSeek API (Phase 2 ≈ $70–170), or all of it if credits pay | Results describe a model that is weaker than the hosted open models (86.0% vs 96.4%). Needs GPU quota, serving setup and handling of preempted spot machines | **Only with free credits** ($300 trial credit, or TPU Research Cloud) |
| 13e | **Gemini CLI free tier** (1,000 requests a day with a Google sign-in) | All token cost, at about 3–10 episodes a day | A different agent *and* model, so it needs a third agent adapter. Free tiers may switch to a smaller model at limits, and inputs may be used by Google | **Reject** for scoring; a possible later robustness arm |
| 14 | **Smaller tasks** (issue-sized instead of feature-sized) | 50%+ per episode | The research shows issue-sized tasks don't separate methodologies | **Reject** |

## Open-weight models

The first version of this study rejected all open models in one line. That conflated free tiers with paid
hosted APIs and assumed only Claude counts. The project's goal (README) is about coding assistants in general,
and the mission only requires that the model stay **fixed within a sweep**, not that it be Claude.

### How good they are

The leaderboard numbers come from the Vals.ai SWE-bench Verified run, updated 1 September 2026, with every model
run in the same mini-SWE-agent harness. The page is now marked "archived" because scores have saturated.

| Model | Open weights | Score | Vals cost per task |
|-------|--------------|-------|--------------------|
| Claude Opus 5 (reference) | no | 97.0% | $1.29 |
| DeepSeek V4 Pro 0813 | yes | 96.4% | $0.10 |
| GLM 5.3 | yes | 95.4% | $0.34 |
| Kimi K3 | yes (modified MIT) | 93.4% | $0.76 |
| GLM 5.3 Flash | yes | 92.0% | $0.02 |
| DeepSeek V4 Flash 0731 | yes | 88.8% | $0.01 |
| Claude Sonnet 5 (reference) | no | 79.6% | $1.49 |
| MiniMax M3 | yes | 75.0% | $0.42 |
| GPT OSS 120B | yes | 33.6% | $0.17 |

A saturated issue-fixing benchmark says little about feature-sized, multi-phase SDD work. These scores show the
top open models are serious candidates; they don't show the models are equal to Claude on our tasks.

### What Phase 2 would cost

The episode estimate is the same as above: 2.7 M cache-read, 0.3 M uncached input and 0.15 M output tokens, and
Phase 2 = 44 baseline + 48 methodology episodes (×1.4), plus a 30% margin. The token counts were estimated for
Claude, so Stage 0 must re-measure them for any other model.

| Model and route | Price (in / out / cache read, $/M) | Per baseline episode | Phase 2 |
|-----------------|------------------------------------|---------------------|---------|
| DeepSeek V4.1 Flash, DeepSeek API (off-peak / peak) | 0.15 / 0.60 / 0.003, doubled at peak | ≈ $0.14–0.29 | ≈ $20–40 |
| MiniMax M3, OpenCode Console | 0.30 / 1.20 / 0.06 | ≈ $0.43 | ≈ $60 |
| **DeepSeek V4 Pro, DeepSeek API** (off-peak / peak) | 0.66 / 1.98 / 0.022, doubled at peak | **≈ $0.55–1.10** | **≈ $80–160** |
| GLM 5.3, OpenCode Console (60% promotion / list price) | 0.56 / 1.76 / 0.104 (list 1.40 / 4.40 / 0.26) | ≈ $0.71–1.78 | ≈ $100–260 |
| DeepSeek V4 Pro, OpenCode Console | 1.74 / 3.48 / 0.145 | ≈ $1.44 | ≈ $210 |
| Kimi K3, OpenCode Console | 3.00 / 15.00 / 0.30, cache write 3.00 | ≈ $3.96 | ≈ $570 |
| *Sonnet 5.5, Anthropic API (for comparison)* | 2 / 10 / 0.10 | ≈ $2.5 | ≈ $370 |
| *Opus 5.5, Anthropic API (for comparison)* | 4 / 20 / 0.20 | ≈ $5.0 | ≈ $730 |

DeepSeek's off-peak price applies outside 01:00–04:00 and 06:00–10:00 UTC on weekdays, which covers European
evenings and nights. DeepSeek bills no cache writes, and its caching is automatic.

### How to run them

1. **Claude Code on DeepSeek, preferred.** Set `ANTHROPIC_BASE_URL=https://api.deepseek.com/anthropic` and a
   DeepSeek key.
   - The agent, the methodology templates and the driver are unchanged. Only the model differs, which is the
     cleanest comparison.
   - Claude model names are mapped by prefix: `claude-opus*` goes to `deepseek-v4-pro`, and `claude-sonnet*`
     and `claude-haiku*` go to `deepseek-flash`.
   - Some features are ignored: `cache_control`, images on V4 Pro, `type: "custom"` tools (which return an
     error) and some MCP block types. A smoke test must confirm that every methodology's phases run.
   - Z.ai offers the same route for GLM (`https://api.z.ai/api/anthropic`), tested by Z.ai with Claude Code 2.0.14.
2. **OpenCode, the second agent.** All 10 templates already install with `--agent opencode`.
   - OpenCode supports OpenRouter, Ollama, LM Studio, vLLM and any OpenAI-compatible endpoint, plus its own
     pay-as-you-go catalogue, the OpenCode Console, which charges 4.6% + $0.31 per credit purchase.
   - `opencode run` gives a headless mode. Its JSON output is not documented on the pages read, so it needs a spike.
   - This changes both the agent and the model, so it belongs to roadmap 4.2, not to a cheap Phase 2.

### Validity and policy notes

- **One model per sweep.** A DeepSeek sweep is its own sweep. Comparing methodologies within it is fair;
  comparing it with a Claude sweep compares models, which the mission puts out of scope.
- **Planning helps weaker models more** (Fan et al.). Effects found on a cheaper model may be larger than on the
  model you use. That makes a second model useful as a robustness check rather than a substitute.
- **Data.** DeepSeek's privacy policy (updated 10 February 2026) says data is processed and stored in the
  People's Republic of China and may be used for training, with an opt-out. Its separate API terms were not
  read. The benchmark sends only the visible brief, the agent's code and the stakeholder exchanges. Hidden tests
  and hidden briefs stay on the host, but the stakeholder's answers come from the hidden brief, so its facts
  would reach the provider bit by bit. Keep tasks free of anything private.
- **Network rule.** The protocol allows network access only to the Anthropic API. A DeepSeek sweep must allow
  `api.deepseek.com` instead and record that in the run metadata.
- **Pinning.** DeepSeek has already retired model names (`deepseek-v4-flash` now serves V4.1). Record the dated
  version the API reports (e.g. `DeepSeek-V4-Pro-0813`) in every run record. Because the weights are open, a
  third party can still reproduce a sweep after the API changes; with a closed model, nobody can.

## Self-hosting a model

Added 2026-12-16, after the owner asked about running a coding agent locally or in Google Cloud so that it costs
nothing.

The agent (Claude Code or OpenCode) already runs locally at no cost. What costs money is the **model**, so
"running locally" means serving an open-weight model yourself. Ollama (from v0.14, January 2026), llama.cpp and
LM Studio accept Claude Code's requests directly: set `ANTHROPIC_BASE_URL` to the local server. No adapter is
needed.

### Which model

The strongest open models are too large to self-host cheaply. GLM 5.3 Flash, for example, has 320 B parameters
(about 330 GB at 8-bit). The best model that fits on one GPU is **Qwen 3.8 27B**:
- 86.0% on the same Vals.ai run, against 96.4% for DeepSeek V4 Pro and 97.0% for Claude Opus 5;
- Apache 2.0 licence;
- about 17 GB at 4-bit, or about 31 GB at 8-bit, before the context cache.

### Where to run it

The planning figure is about 150 k output tokens per episode. With prefix caching, the long repeated prompt is
cheap to re-read, so time per episode is mostly output speed. All speeds and hours below are estimates from
memory bandwidth, not measurements.

| Where | Per episode | Phase 2 (≈ 92 episodes, +30%) | Verdict |
|-------|-------------|-------------------------------|---------|
| This laptop (16 GB RAM, CPU only) | Qwen 3.8 27B doesn't fit. A small model takes about 4–8 h | About 400+ hours with the laptop unusable, and a model too weak for the tasks | Reject |
| Google Cloud, one L4 (24 GB), one episode at a time | About 2–3 h; ≈ $0.6 on spot, ≈ $1.8 on demand | ≈ $100–270 and about 2 weeks on one GPU. Weights leave little room for long contexts | Possible, not attractive |
| Google Cloud, one A100 80 GB, 4–6 episodes in parallel | Shares the GPU | ≈ 35–45 GPU hours: ≈ $70–90 on spot, ≈ $130–170 on demand | Best self-hosted setup |
| *DeepSeek V4 Pro API, for comparison* | ≈ $0.55–1.10 | ≈ $80–160, with a stronger model and no setup | — |

Spot machines can be reclaimed at any time. A reclaimed episode is an infrastructure failure and is rerun, as
for a plan usage limit.

### When it is free

- **Google Cloud's $300 new-account credit, valid 90 days.** Free-trial accounts can't use GPUs or request quota.
  You must upgrade to a paid account first; the remaining credit carries over. Users report that GPU quota can
  stay at zero for days after upgrading, or be refused. If quota is granted, $300 covers Phase 2 on a spot A100.
- **TPU Research Cloud.** Google gives free Cloud TPU time to accepted research projects; other Google Cloud
  services are still billed. Serving a model on TPUs takes more setup than on GPUs. The programme's GitHub
  repository was archived in April 2026, so check that it still accepts applications.

### Verdict

Self-hosting is worth doing only as a free second-model arm, paid by credits. Otherwise:
- **for $0 marginal cost and the strongest model,** your Claude plan stays first;
- **for a cheap open model,** the DeepSeek API is cheaper per unit of quality.

If the $300 credit is used, record the exact weights (Hugging Face revision), quantisation and vLLM version in
every run record. Self-hosted open weights are the most reproducible option of all, because anyone can rerun
the same files.

## Plan sizing: what to measure first

Anthropic's help pages confirm the following, but publish no token allowance per plan, so capacity must be
measured:
- Pro and Max plans have a five-hour session limit and a weekly limit, **shared by Claude and Claude Code**;
- prices are Pro $20, Max $100 (5× Pro) and Ultra $200 per month (10× weekly, with no five-hour limit for
  verified accounts);
- Max's monthly API credits can't be used in Claude Code.

1. Run the 2-episode smoke test on your plan, then read the share of your weekly limit it used (Claude Code's
   `/usage` or claude.ai settings).
2. Compute episodes per week = 100% ÷ (share used per episode), leaving headroom for your own daily use.
3. Then choose:
   - **Fits on your current plan in about 2–4 weeks:** stay.
   - **Doesn't fit:** compare one month on a higher tier (Max $100 or Ultra $200) with API cost at the table
     above. Upgrading for one month is likely cheaper than the API for Opus 5.5 if the allowance covers about
     40+ episodes, but only the measurement can tell.

A secondary source claims that headless Claude Code use on a plan draws from a separate monthly credit pool since
June 2026. **This could not be confirmed on any Anthropic page**, so it isn't used here. The smoke test would
reveal it in practice.

## Recommended least-costly path

| Step | Cost |
|------|------|
| Roadmap 2.1–2.6: harness built and tested on the fake agent | $0 |
| Smoke test, 2 episodes, on your plan | $0 beyond the subscription |
| Phase 2 pilot, 74 episodes (A/A folded in), on your plan, batches launched by you | $0 beyond the subscription; time-bound by the limits |
| Optional cheap check: rerun the smoke test on Claude Code + DeepSeek V4 Pro (2 episodes) | ≈ $2–3, needs a DeepSeek key and your approval |
| Before Phase 3: apply for research credits; decide plan tier vs API from the measured share of the limit per episode; pre-register sequential stopping and successive halving | Decided with measurements, not estimates |

Applying this path changes protocol §9 (A/A folded into Stage 1; sequential stopping added) and §10 (plan
capacity measured first). Those edits wait until PR #9 is reviewed.

## Sources

- Claude Code on Pro/Max plans: https://support.claude.com/en/articles/11145838-using-claude-code-with-your-pro-or-max-plan
- Plans and prices: https://claude.com/pricing · Max plan: https://support.claude.com/en/articles/11049741-what-is-the-max-plan
- AI for Science programme: https://support.claude.com/en/articles/11199177-anthropic-s-ai-for-science-program ·
  rules: https://www.anthropic.com/ai-for-science-program-rules
- External Researcher Access programme: https://support.claude.com/en/articles/9125743-what-is-the-external-researcher-access-program
- API prices: Anthropic's model price sheet as of 2026-11-03 (also in protocol §10)
- Successive halving and Pareto re-analysis: Srinivasan & Menzies, https://arxiv.org/pdf/2611.21515
- Planning helps weaker models more: Fan et al., https://arxiv.org/abs/2609.20804
- Open-model scores: Vals.ai SWE-bench Verified (updated 2026-09-01), https://www.vals.ai/benchmarks/swebench
- DeepSeek prices: https://api-docs.deepseek.com/quick_start/pricing · Anthropic-compatible endpoint:
  https://api-docs.deepseek.com/guides/anthropic_api · privacy policy:
  https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html
- GLM with Claude Code: https://docs.z.ai/devpack/tool/claude
- OpenCode providers, models and Console prices: https://opencode.ai/docs/providers/ ·
  https://opencode.ai/docs/models/ · https://opencode.ai/docs/zen/
- Self-hosting: Ollama with Claude Code, https://docs.ollama.com/integrations/claude-code ·
  Google Cloud free trial, https://docs.cloud.google.com/free/docs/free-cloud-features ·
  Google Cloud GPU and spot prices, https://cloud.google.com/products/compute/gpus-pricing and
  https://cloud.google.com/spot-vms/pricing ·
  TPU Research Cloud, https://sites.research.google/trc/about/ ·
  Gemini CLI quotas, https://geminicli.com/docs/resources/quota-and-pricing ·
  GLM 5.3 Flash, https://huggingface.co/zai-org/GLM-5.3-Flash ·
  Qwen 3.8 27B (secondary source), https://www.morphllm.com/qwen-3-8
- Web pages read 2026-12-13; self-hosting sources read 2026-12-16.
- Issue-sized tasks don't separate workflows: [How to evaluate SDD methods](reports/Evaluating%20SDD%20methodologies.md)
