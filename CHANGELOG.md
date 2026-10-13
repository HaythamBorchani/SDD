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

## 2026-10-13

- Wrote the project constitution: `specs/mission.md`, `specs/tech-stack.md`, `specs/roadmap.md`.
- Specified the Recipe CRUD feature (`specs/2026-10-13-recipe-crud/`) with requirement IDs,
  non-functional requirements and a validation coverage table. Not yet implemented.
- Added workflow skills (constitution, feature-spec, clarify-spec, changelog) and `prompts.md`.
- Added `backlog/` for dated research notes on ideas not yet on the roadmap (as in the course's lesson 14).
