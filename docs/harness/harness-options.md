# Benchmark harness options

**Status:** roadmap 1.4, written 2026-12-11. Decided: option D, recorded in [the harness decision](../decisions/2026-12-11-harness.md).
**Inputs:** [evaluation report](../research/reports/Evaluating%20SDD%20methodologies.md) (harness section),
[methodology dossiers](../methodologies/README.md) ("Running it headless" sections), current docs of each option (sources at the end).

## 1. What the harness must do

Derived from the dossiers and the evaluation report. Every option is scored against these.

| # | Need | Why |
|---|------|-----|
| H1 | Run Claude Code headless at a pinned version and model | The agent and model are fixed; only the methodology varies |
| H2 | Install a methodology's files into the workspace before the run | Each arm is a template: skills, AGENTS.md/CLAUDE.md, config, spec folders |
| H3 | Run a method as several phases, each either a **fresh** session or a **resumed** one | Spec Kit runs one command per session; Pocock keeps grill → spec → tickets in one session and implements each ticket fresh; OpenSpec splits propose and apply |
| H4 | Answer **gates** with one simulated stakeholder that holds a hidden brief | Clarification questions, approvals; the same stakeholder and policy for every arm, the no-spec control included |
| H5 | Keep acceptance tests hidden and score in a separate step | Methods have their own tests and validators; scoring must not be visible to them |
| H6 | Carry repo state through **chains** of change requests | Multi-change tasks are the only way to measure living specs and regressions |
| H7 | Isolate runs: fresh container, CPU/memory limits, network control | Infrastructure alone moves agent scores by several points |
| H8 | Record per phase: transcript, tokens, cost, wall time, turns, gate exchanges | Cost and intervention metrics; auditability |
| H9 | Run many trials in parallel, locally (Docker Desktop on Windows) and optionally in the cloud | About 630 runs in the full protocol |
| H10 | Low build and maintenance cost; reproducible | Small team; results must be re-runnable |

## 2. The options

### A. Harbor (v0.28.0, 2026-12-03)

Harbor is the harness behind Terminal-Bench 2.0, by the same team.

- **Tasks** are folders: `instruction.md`, `task.toml` (timeouts, CPUs, memory, storage, network mode, allowed hosts, env), `environment/` (Dockerfile or compose), `tests/test.sh`, optional `solution/solve.sh`. Tasks do not depend on Harbor itself; other frameworks can run them.
- **Verifier**: Harbor uploads `tests/` to `/tests/` **after** the agent runs. The test script writes a number to `/logs/verifier/reward.txt` or labelled metrics to `reward.json`. A separate verifier container is optional. This matches H5 directly; `reward.json` can carry partial pass rate, regression counts and lint results.
- **Agents**: `claude-code` is pre-integrated (`harbor run -a claude-code -m anthropic/<model> --ak max_turns=…`). It takes a native `settings.json` through `--ak config=…`, reuses a version already installed in the image, records ATIF trajectories and token usage by model (since v0.23), and can resume between steps. **Custom agents** are Python classes (`BaseInstalledAgent` with `install()` and `run(instruction, environment, context)`, or `BaseAgent`) selected with `-a module:Class`.
- **Multi-step tasks**: `steps/step-N/` folders, each with its own instruction and optional tests. Filesystem changes persist between steps. A step can require a minimum reward from the previous one. Each step starts a new conversation unless `--resume-trajectory` is set. This matches H6.
- **Simulated user**: `--user-agent`/`--user-model` with `--bridge acp`. The user agent receives the task instruction and a persona; the agent under test **starts without the instruction** and learns the task through conversation. Turn limits, ending rules and support for `AskUserQuestion` are not documented.
- **Environments and scale**: local Docker (default), Podman and others, plus many cloud sandboxes (Daytona, Modal, E2B, EC2, GKE…). `-n` sets concurrency (default 4); `-k` sets attempts.

**Fit.** H1, H5, H6, H7, H9 and H10 are covered natively, and H2 is covered by the task's Dockerfile. **H3 and H4 are not**: the built-in claude-code agent runs one prompt per step. The simulated-user mode inverts our design: in our protocol the agent sees the visible brief and the stakeholder holds a hidden, more detailed one, and gates are method-specific stops, not a free conversation. H8 is partial: per-step trajectories and tokens are recorded, but gate exchanges are not.

### B. Inspect AI with `inspect_swe` (v0.3.2, 2026-11-19)

Inspect is the UK AI Security Institute's evaluation framework; `inspect_swe` (Meridian Labs) wraps coding-agent CLIs as Inspect agents.

- `claude_code()` runs Claude Code unattended in an Inspect sandbox (usually Docker) and proxies its model calls through Inspect. It takes a pinned `version`, an appended or replacement system prompt, `skills`, MCP servers, `disallowed_tools`, per-tier models and `attempts`.
- Inspect brings strong tooling: an eval log viewer, `eval-set` retries, scorers, and analysis helpers.
- `inspect_harbor` runs Harbor task folders inside Inspect, but **multi-step tasks raise an error**, and Harbor's agent timeout is ignored.
- Multi-turn use, session continuation and answering `AskUserQuestion` are not documented for `claude_code()`. Centaur mode exists for a human working beside Claude Code, not for a simulated one.

**Fit.** H1, H5, H7, H8 (logging) and H9 are good. H3 and H4 would need a custom Inspect agent around the sandbox bridge. H6 needs our own chaining, since the Harbor bridge cannot run multi-step tasks. Proxying model calls through Inspect means Claude Code does not talk to the API directly. That is fine for scoring but makes Claude Code's own cost reports less direct.

### C. Custom runner on the Claude Agent SDK

Build our own: Docker containers we manage, and inside each one a Python driver that runs Claude Code through the Agent SDK.

- The SDK can **answer `AskUserQuestion` programmatically** through the `canUseTool` callback: 1–4 questions per call, 2–4 options each, free-text answers allowed. It is not available inside subagents.
- Sessions can be **resumed or started fresh** per phase, which covers H3 exactly. Every call reports usage and cost. Hooks can log each tool call.
- Everything else is ours to build: images, resource limits, network policy, hidden-test mounting, parallelism, retries, result storage, chains.

**Fit.** H1–H4 and H8 are the best of the three. H5–H7, H9 and H10 are all our own work. This is the "custom runner" the tech stack originally assumed.

### D. Hybrid: Harbor for tasks and scoring, our Agent SDK driver as a custom Harbor agent (recommended)

- **Tasks** use Harbor's format: each benchmark task is a Harbor task, and each change in a chain is a Harbor step.
- **The agent** is one custom Harbor agent class, `SddAgent(BaseInstalledAgent)`. Its `install()` copies the methodology template and the pinned Claude Code into the container. Its `run()` starts our **methodology driver**, a Python program that uses the Agent SDK.
- **The driver** reads the arm's phase script from the methodology's `meta.yaml`: phases, fresh or resumed session, prompts, gate points and caps. It runs those phases. At every gate, it asks the **stakeholder** and writes the exchange to a log.
- **The stakeholder** is an LLM that holds the hidden brief. Two places it could run:
  - **Outside the container (recommended):** the driver reaches it over a tiny local HTTP service. The hidden brief never enters the agent's filesystem.
  - **Inside the container:** simpler, but the brief must then be locked away from the agent.
- **Scoring** uses Harbor: hidden `tests/` are uploaded after the run. The verifier writes `reward.json` with the pass fraction, regressions and hygiene metrics. Harbor handles containers, limits, concurrency, cloud sandboxes and result archives.
- **Portability:** tasks stay plain Harbor folders, so they can later run under Inspect (single-step tasks) or other harnesses.

## 3. Comparison

| Need | A. Harbor alone | B. Inspect + inspect_swe | C. Custom SDK runner | D. Hybrid (Harbor + SDK driver) |
|---|---|---|---|---|
| H1 pinned Claude Code + model | Yes | Yes | Yes | Yes |
| H2 install methodology files | Yes (Dockerfile) | Yes (sandbox image) | Build it | Yes (`install()`) |
| H3 fresh/resumed phases | One prompt per step; resume across steps | Not documented | **Yes** | **Yes** |
| H4 gate stakeholder with hidden brief | Simulated user, but inverted design | Custom agent needed | **Yes (`canUseTool`, resume)** | **Yes** |
| H5 hidden tests, separate scoring | **Yes (uploaded after run)** | Yes (scorer) | Build it | **Yes** |
| H6 chains | **Yes (multi-step, files persist)** | Build it; Harbor bridge rejects multi-step | Build it | **Yes** |
| H7 isolation, limits, network | **Yes** | Yes | Build it | **Yes** |
| H8 per-phase records + gate logs | Trajectories, tokens; no gate log | Strong logs; costs proxied | **Yes** | **Yes** |
| H9 parallel, local + cloud | **Yes (`-n`, many sandboxes)** | Yes | Build it | **Yes** |
| H10 build / maintenance cost | Lowest, but cannot run our gates | Medium | Highest | **Medium: one agent class + driver + stakeholder** |

## 4. Recommendation

Choose **D**: Harbor for task format, containers, scoring, chains and scale, plus our own methodology driver on the Claude Agent SDK as a Harbor custom agent.

- It is the only option that covers all ten needs without building container orchestration ourselves.
- Our code is limited to the parts that are unique to this benchmark: methodology phases, gates and the stakeholder.
- Harbor and the SDK are both actively released. Pinning their versions in each run record is part of the protocol.

**Changes this implies for `tech-stack.md`** (made only after approval):
- add `harbor` and `claude-agent-sdk` as dependencies;
- add Docker Desktop as the local runtime;
- replace the "custom runner / `src/sddbench/runner/`" description with a Harbor custom agent, a driver and a stakeholder service;
- adopt the Harbor task folder format for `tasks/`, keeping hidden material in `tests/`.

## 5. Risks and the spikes that settle them

Each risk is checked by a half-day spike before 2.2 starts. These are proposed for the first Phase 2 feature.

| Risk | Spike |
|---|---|
| A custom `BaseInstalledAgent` cannot reach a stakeholder service outside the container (network mode, allowed hosts) | Run one Harbor task with a custom agent that makes one HTTP call to a host service. |
| Skills such as Spec Kit's ask questions in plain text rather than through `AskUserQuestion` | Drive Spec Kit's `/speckit-specify` through the SDK. Check whether its Q1–Q3 tables arrive as text (gate = end of turn, then resume) or as a tool call. The driver must handle both. |
| Claude Code runs on Windows hosts only through Docker; path, line-ending and PowerShell issues | Run all spikes in Linux containers on Docker Desktop; never on the host. |
| Harbor's per-step resume interacts badly with our own session handling | Use Harbor steps only for chain boundaries, and manage sessions inside the driver. |
| Cost per trial is unknown | Measure the first pilot run before the protocol fixes the number of tasks and runs (1.5). |

## 6. Decisions for the owner

1. Approve option D, or choose another.
2. Where the stakeholder runs: outside the container (recommended) or inside it.
3. Local Docker only for the pilot, with a cloud sandbox added later if parallelism is needed (recommended); or cloud from the start.

## Sources

- Harbor docs: [tasks](https://docs.harborframework.com/tasks/overview), [task configuration](https://docs.harborframework.com/tasks/configuration), [verifier](https://docs.harborframework.com/tasks/verifier), [multi-step tasks](https://docs.harborframework.com/tasks/multi-step), [pre-integrated agents](https://docs.harborframework.com/agents/pre-integrated-agents), [custom agents](https://docs.harborframework.com/agents/custom-agents), [simulate a user](https://docs.harborframework.com/jobs/simulate-a-user), [run a job](https://docs.harborframework.com/jobs/run-a-job), [sandboxes](https://docs.harborframework.com/sandboxes/pre-integrated-sandboxes), [changelog](https://docs.harborframework.com/changelog)
- Inspect: [inspect_swe](https://meridianlabs-ai.github.io/inspect_swe), [claude_code()](https://meridianlabs-ai.github.io/inspect_swe/claude_code.html), [inspect_harbor task mapping](https://meridianlabs-ai.github.io/inspect_harbor/tasks.html), [Inspect sandboxing](https://inspect.aisi.org.uk/sandboxing.html), [inspect-swe on PyPI](https://pypi.org/project/inspect-swe/)
- Claude Agent SDK: [handling user input and AskUserQuestion](https://code.claude.com/docs/en/agent-sdk/user-input)
- Background: [Terminal-Bench 2.0 announcement](https://www.tbench.ai/news/announcement-2-0), [Anthropic on infrastructure noise](https://www.anthropic.com/engineering/infrastructure-noise)
