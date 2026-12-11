# Decision: benchmark runs use the owner's Claude Code plan, launched by the owner

**Date:** 2026-12-11 · **Status:** decided by the owner (the plan and their role) and the agent (how it's done) ·
**Roadmap:** 1.5 follow-up

## Decision

1. **Billing.** The owner's own benchmark runs authenticate with the owner's Claude Code subscription, not a
   pay-per-token API key.
2. **Who launches.** The owner starts each batch on their own machine and watches it. Everything inside a batch
   stays automated, including the simulated stakeholder, so every arm is treated the same.
3. **How it authenticates.** The owner runs `claude setup-token` once. This creates a one-year subscription token,
   which the docs present for "CI pipelines and scripts where browser login isn't available"
   ([Claude Code authentication](https://code.claude.com/docs/en/authentication#generate-a-long-lived-token)).
   - The harness passes it to each run container as `CLAUDE_CODE_OAUTH_TOKEN`.
   - The harness **unsets `ANTHROPIC_API_KEY`** in the container, because an API key outranks the token and
     would silently bill the API instead.
   - The driver never uses `--bare`, which ignores the token.
4. **Two driver backends.**
   - `plan`: drives the Claude Code CLI headless (`claude -p`, streamed JSON in and out) with the owner's token.
   - `api`: uses the Claude Agent SDK with an API key, for anyone else who reruns the benchmark.

   SDD Bench never offers subscription login to other users. The Agent SDK docs don't allow third-party
   developers to offer claude.ai login in products built on the SDK
   ([Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview)).
5. **Cost is still reported in dollars.** Every run's tokens are converted with the protocol's fixed price sheet,
   so arms stay comparable and anyone with an API key can estimate their own cost.

## Why

- The owner asked to use their current plan, with themselves involved.
- A one-year token designed for scripts is the documented route for headless use of a subscription.
- Keeping the stakeholder automated preserves the protocol's fairness rule: the same instrument for every arm.

## Consequences

- **Usage limits replace the dollar budget.** Plans have usage limits that reset over time. Phase 2's
  92 episodes are spread over days or weeks, in batches the owner launches. A run cut off by a usage limit is
  an **infrastructure failure**, rerun later, never scored. Otherwise heavier methods, which hit limits more
  often, would be penalised for the plan rather than the method.
- **The token is a secret.**
  - It lives only in the owner's environment.
  - It is never committed or written to run records.
  - It is redacted from transcripts before anything is stored or published.
  - The agent inside the container could read it. That risk is accepted only for the owner's own runs, in
    throwaway containers with network limited to Anthropic.
- **Model.** The model is whichever one the owner's plan gives Claude Code. The protocol's pin
  (`claude-opus-5-5`) applies if the plan allows it, and the model actually used is recorded in every run.
- **Roadmap 2.2's spike** gains one check: that `claude -p` with streamed JSON can deliver the agent's questions
  to the driver and return the stakeholder's answers.
- **Owner action (roadmap 2.0).** Run `claude setup-token` and keep the token in a local environment variable.
  An Anthropic API key is no longer needed for the owner's runs.
- **Still to confirm.** The owner should check that their plan's terms cover running benchmark batches through
  a script; this record does not settle that.
