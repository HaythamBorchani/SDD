# Project rules

This project uses the Kiro spec workflow. Specs live in `.kiro/specs/<feature-name>/`
(`requirements.md` → `design.md` → `tasks.md`; `bugfix.md` for bugs). Templates are in `.kiro/templates/`.

Read the steering files before every task; they are always in force:

@.kiro/steering/product.md
@.kiro/steering/tech.md
@.kiro/steering/structure.md

Rules:

- Never write code before the feature's `tasks.md` is approved, except through `/quick-spec` for small changes.
- Do one task at a time. Tick it in `tasks.md` when its tests pass, then stop and report.
- When a spec file changes, update the files downstream of it (`/spec-sync`) before writing more code.
- Every acceptance criterion is cited by at least one task; every task cites the criteria it satisfies.
