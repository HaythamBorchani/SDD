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
