# Decision: the first two methods to benchmark

**Date:** 2026-12-23 · **Status:** methods chosen by the owner; reasons and replan by the agent · **Roadmap:** 1.6

## Decision

1. **Phase 2 compares GitHub Spec Kit v1.5.0 and OpenSpec v2.3.0 against the no-spec baseline.**
   - Spec Kit runs its full path (constitution, specify, clarify, plan, checklist, tasks, analyze, implement,
     converge capped at 3), as in its [dossier](../methodologies/spec-kit.md).
   - OpenSpec runs its core profile with project scope: propose, apply, CLI archive, as in its
     [dossier](../methodologies/openspec.md).
   - The baseline gets the task text, the same stakeholder channel and the same caps
     ([protocol](../protocol.md) §2–§5).
2. **The Phase 2 pilot keeps the protocol's grid:** 3 arms × 8 items × K=3 = 72 episodes in Stage 1, after a
   2-episode Stage 0, on the owner's Claude Code plan
   ([billing decision](2026-12-11-agent-billing.md)).
3. **The other eight methods move to Phase 3**, in the order below, cut by screening if the budget requires it.

## Why these two

- **Widest contrast between the methods.** Spec Kit is the heaviest popular method (most documents, gates and
  self-checks); OpenSpec is the lightest that keeps a living spec, updated by merging change deltas. Ceremony and
  spec lifetime are the two axes the research expects to matter
  ([literature review](../research/reports/SDD%20methodologies%20literature%20review.md)).
- **Ties into the only existing head-to-head benchmark.** Both were arms in the Uvik benchmark, so our pilot can be
  read next to it, with the harness held fixed this time.
- **Tests a claim nobody has measured.** OpenSpec's living spec should help most across a chain of changes. No
  published study runs more than one change on the same code; the pilot's chain item is the first measurement.
- **Fewest deviations.** Both install with their own pinned, non-interactive installers (`specify init`,
  `openspec init`), so the arms are the upstream methods, not reproductions.
- **Already scoped in the harness work.** Row 2.2's spike on Spec Kit's clarify questions was planned for this
  case.

## Not chosen for Phase 2

| Method | Why it waits |
|--------|--------------|
| AWS AI-DLC | Heaviest arm; its gates need a recorded human turn, still unchecked through the driver |
| Kiro | A reproduction of a proprietary tool, not the upstream method |
| BMAD v7 | Rebuilt eleven days before the literature review; least settled |
| DLAI template | Built in this repo: home-advantage bias |
| Superpowers, Pocock, PRP, Anthropic | Execution-discipline and light methods; more informative once the heavy-vs-light contrast is measured |

## Threat recorded

This repository is developed with OpenSpec. Familiarity could leak into the OpenSpec arm through task design or
glue prompts. Mitigations, from the protocol: the same capped tuning budget for every arm (§9), frozen
configurations, skill prompts never paraphrased, and tasks written to the §4 rules before any arm is run on them.

## Replanned roadmap

- **Phase 2:** rows rewritten for these three arms. Row 2.0 now lists what the owner installs: the Claude Code CLI,
  `uv`, a `claude setup-token` token and Docker Desktop. A Docker-free local pilot is added as row 2.1b with
  status *proposed*. The owner chooses between it and going straight to the full harness.
- **Phase 3:** order of the remaining arms: Superpowers, Pocock, Kiro, BMAD, PRP, Anthropic, DLAI template, AI-DLC.
  Execution-discipline methods come first, so each family is represented early. Then the reproduced and newest
  methods, then the home-built template, then AI-DLC once its gate check passes.
- **Phase 4:** unchanged.
