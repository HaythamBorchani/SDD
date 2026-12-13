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
5. **Apply for free credits** if you are attached to a research institution. Anthropic's AI for Science programme
   lists up to $20,000 in API credits and includes computer science.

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
| 13 | **Open-weight or free-tier models** (local, or through OpenCode or a gateway) | All token cost | Not Claude. Free tiers are rate-limited and not reproducible | **Reject** for scoring; acceptable only for debugging the harness |
| 14 | **Smaller tasks** (issue-sized instead of feature-sized) | 50%+ per episode | The research shows issue-sized tasks don't separate methodologies | **Reject** |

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
- Issue-sized tasks don't separate workflows: [How to evaluate SDD methods](reports/Evaluating%20SDD%20methodologies.md)
