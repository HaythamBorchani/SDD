# Changelog

What shipped, grouped by date, newest first. Updated on each feature branch before merging
(`changelog` skill). New dates are added at the top; existing entries are never rewritten.

<!--
Format for a new date (copy above the newest date):

## YYYY-MM-DD

### <Feature name> — `specs/YYYY-MM-DD-<feature-name>/`

- One bullet per meaningful change, in plain words (what a user or developer can now do).

**Deviations from spec:** where the shipped code differs from requirements.md / plan.md, and why.
**Lessons → constitution:** rules proposed for tech-stack.md / mission.md because of this feature.
**Next:** follow-ups, tech debt or questions for the next feature spec.

Omit any bold line that has nothing to say. Work not tied to a feature goes as plain bullets
directly under the date heading.
-->

## 2026-12-11

- Wrote the project constitution: SDD Bench, a library of spec-driven development methodologies packaged as templates plus a harness to benchmark them with a fixed coding agent.
- Added a literature review of SDD methodologies and a research report on how to evaluate them, with their research notes (`docs/research/`).
- Added methodology dossiers for nine methods and a no-spec control as Markdown, HTML documents and slides, generated from `docs/methodologies/source/` by `build.py`.

**Deviations from spec:** the research and dossier phases ran without feature spec folders; their outputs live in `docs/` as the roadmap rows state.
**Lessons → constitution:** consider a rule that documentation-only roadmap phases need no requirements/plan/validation folder.
**Next:** review the research (roadmap 1.1–1.3), then document benchmark harness options (1.4) and the evaluation protocol (1.5).

## 2026-12-11 (later)

- Chose the benchmark harness: Harbor for tasks, containers, hidden-test scoring and chains, plus a Claude Agent SDK driver as a custom Harbor agent; the simulated stakeholder runs outside the container; the pilot runs on local Docker.
- Switched this repo's own workflow from the DeepLearning.AI course template to OpenSpec 2.3.0 in autonomous mode; the template is preserved at tag `dlai-template-v1`.
- Added the review hub `docs/index.html`, which renders every project document as HTML with working links (`python docs/build_docs.py`).
- Renamed the template dossier to "DeepLearning.AI course template".

**Deviations from spec:** none; decisions recorded in `docs/decisions/`.
**Lessons → constitution:** documentation rows skip the OpenSpec propose/apply steps (now in `AGENTS.md`).
**Next:** roadmap 1.5, the evaluation protocol. Owner action: install Docker Desktop before roadmap 2.2.

## 2026-12-11 (templates)

- Every methodology can now be installed into any repository at its pinned version with
  `python methodologies/instantiate.py <method> <your-repo> [--agent claude|opencode]`.
  The command checks prerequisites and existing files first, and writes nothing if a check fails.
- Each method has a prompt sheet (`methodologies/<method>/PROMPTS.md`) with the prompt to paste for each phase
  and what to check before moving on.
- Upstream files (Pocock, Superpowers, PRP, DLAI tag) are fetched at the pinned commit or tag. Spec Kit,
  OpenSpec and BMAD run their own installers. Kiro and the Anthropic workflow are written here as commands
  and templates.
- The dossiers, the hub and the README link to the templates. The first pytest suite has 54 tests.

**Deviations from spec:** none. Superpowers loads its bootstrap skill from the rules file instead of its
plugin hook; this is recorded in its `meta.yaml`.
**Lessons → constitution:** `tech-stack.md` layout now lists `instantiate.py` and `PROMPTS.md`.
Git-step placeholders must be resolved in every field, which a real install caught and a test now covers.
**Verified on the dev machine:** kiro, anthropic, no-spec, pocock, superpowers, prp, dlai-template and openspec,
installed for both agents. Not verified here: spec-kit (needs uv) and bmad (needs uv), whose prerequisite check
correctly refuses. BMAD's `npx skills add …#v7.2.1` step was run by hand and installs the skills.

## 2026-12-11 (GitHub Pages)

- The repository is public, and the review hub is published with GitHub Pages from `docs/` on `main`
  at https://haythamborchani.github.io/SDD/.
- Links from the hub to files outside `docs/` (constitution, AGENTS.md, CHANGELOG, prompt sheets' sources)
  now open on GitHub, so no published link breaks; `docs/.nojekyll` serves the files as they are.

**Deviations from spec:** none.
**Lessons → constitution:** none.

## 2026-12-11 (protocol)

- Wrote the evaluation protocol (`docs/protocol.md`): fixed conditions for every arm, task rules and strata,
  the fact-brief stakeholder, primary and secondary metrics, the analysis model, the four stages with exit
  criteria, and a budget (Phase 2 about $730 on Opus 5.5, about $370 on Sonnet 5.5).
- Settled the ten open decisions from the evaluation report.
- Scored tasks will live in a separate private repository, because this repository is now public.
- WebSearch and WebFetch are denied to every arm, to prevent contamination.

**Deviations from spec:** the simulator defaults to a different Claude model rather than a different model
family (one API key); a second-family sensitivity run covers it when a second key is available.
**Lessons → constitution:** none yet. The analysis libraries are added to `tech-stack.md` with roadmap 2.6.
**Next:** roadmap 1.6, pick the first two methods and replan Phase 2 with the protocol's numbers.

## 2026-12-11 (plan billing)

- Benchmark runs use the owner's Claude Code plan, through a `claude setup-token` token, and the owner launches
  each batch. The simulated stakeholder stays automated.
- The driver gets two backends: Claude Code headless on the owner's plan, and the Agent SDK with an API key for
  anyone else.
- A run cut off by a usage limit counts as an infrastructure failure and is rerun.
- Dollar costs are still computed from tokens for comparison.

**Deviations from spec:** none. Decision recorded in `docs/decisions/2026-12-11-agent-billing.md`.
**Lessons → constitution:** `tech-stack.md` driver row lists both backends.
