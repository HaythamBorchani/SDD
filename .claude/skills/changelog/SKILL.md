---
name: changelog
description: Update CHANGELOG.md in the project root with what shipped, grouped under date headings, using git history and the feature's spec. Use before merging a feature branch, or when the user asks to create or update the changelog.
---

# Changelog skill

Use this on a feature branch after its `validation.md` passes, before merging.
You record what shipped; you do NOT change application code.

## Format

- `CHANGELOG.md` lives in the project root, with one `# Changelog` title.
- Date headings `## YYYY-MM-DD`, newest first. Use the date of the commits.
- Under a date: one `### <Feature name> — specs/<folder>/` block per feature, plus plain bullets for other work.
- The full template is in the HTML comment at the top of `CHANGELOG.md`.

## Steps

1. **If `CHANGELOG.md` does not exist:** read the whole `git log`, group commits by date
   (newest first), write one bullet per meaningful commit, and create the file with the format above.
   Then stop and show it to the user.
2. Find the newest date heading in `CHANGELOG.md`.
3. List what is new since then: `git log --since=<that date> --date=short --pretty="%ad %s"`
   and `git diff main...HEAD --stat` for the current branch.
4. Find the current feature in `specs/roadmap.md` and read its `requirements.md`, `plan.md` and `validation.md`.
5. Write the bullets in plain words for a reader six months from now: what can a user or
   developer do now? Merge small commits into one bullet. Skip noise (typos, formatting, merge commits).
6. Compare the shipped code with the spec. Fill "Deviations from spec". If a deviation is large,
   ask the user whether to update the spec before continuing.
7. Under "Lessons → constitution", propose (don't apply) rule changes for `tech-stack.md` / `mission.md`.
8. Add the entry at the top: under today's date heading if it already exists, otherwise under a new one.
9. Show the entry to the user and stop. Commit it with the feature branch after they approve.

## Rules

- Never edit or delete older entries.
- One line per bullet, past tense.
- Running it twice with nothing new should change nothing; say "nothing new since <date>" instead.
