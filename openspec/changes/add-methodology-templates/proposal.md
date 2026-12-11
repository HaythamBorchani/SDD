# Proposal: ready-to-use methodology templates

## Why

Each methodology has a written dossier, but nothing a user can install. To try a method today, a reader must
translate the dossier into files, commands and prompts by hand. The benchmark needs the same packaged form,
because each arm must be set up identically every run. One folder per method, plus a single install command,
serves both needs.

This change brings forward the packaging part of Roadmap 2.3 ("two templates") and 3.1 ("remaining templates")
for **all ten methods**, without the benchmark-specific parts (pre-filled constitutions, harness gates).
It also adds a Phase 1 documentation row, Roadmap 1.4b "Ready-to-use templates".

## What Changes

- New `methodologies/<id>/` folder for each of the ten dossier methods. Each holds:
  - `meta.yaml`: upstream source, pinned version or commit, licence, prerequisites, install steps, and
    phases with their prompts and gates.
  - `PROMPTS.md`: a copy-paste prompt sheet for each phase.
  - `template/`: files we write ourselves, only where upstream has no installer
    (Kiro, Anthropic workflow, no-spec, DLAI and Superpowers adapters, the PRP rules file).
- New `methodologies/instantiate.py <id> <target> [--agent claude|opencode] [--dry-run] [--force]`.
  - It checks prerequisites and plans every action before writing.
  - It refuses to overwrite files unless `--force` is given.
  - It runs the upstream installer or fetches upstream files at the pinned ref. Nothing upstream is vendored
    into this repo.
- New `methodologies/README.md`: a table of methods with a one-line install for each.
- Tests in `tests/` for the folders' schema, dry runs, copies, overwrite protection, missing prerequisites and
  pinned git fetches (from a local fixture repo, no network).
- Dossiers and the HTML hub link to each method's template and prompt sheet.

## Capabilities

### New Capabilities

- `methodology-templates`: each methodology is described as data and can be installed into any repository at
  its pinned version, with a prompt sheet for each phase.

### Modified Capabilities

None (no specs exist yet).

## Impact

- New top-level `methodologies/` and `tests/` folders, both already in the layout in `specs/tech-stack.md`.
- No new dependency. The script uses the Python standard library plus PyYAML, which `tech-stack.md` already
  lists.
- Install steps call `git`, `npx`, `uvx` or `openspec` on the user's machine. The script checks each one first.

## Out of scope

- Benchmark arm specifics: pre-filled constitutions, fixed gate answers and the harness driver (Roadmap 2.2–2.5).
- The `sddbench` package, Typer CLI and Pydantic models (Roadmap 2.1). The script moves into the CLI there.
- Agents other than Claude Code and OpenCode.
- Checking each method's own quality: that is the benchmark's job.

## Assumptions

- **All ten methods now, not two.** Packaging is cheap and documentation-like. It answers the owner's direct
  request, and it doesn't pre-empt the choice of the first two benchmark arms (Roadmap 1.6).
- **Fetch upstream at a pinned ref instead of vendoring.** This keeps licences clean (BMAD has no SPDX
  licence) and makes the pin the single source of truth.
- **The standalone script lives in `methodologies/`, not `src/sddbench/`.** The package doesn't exist yet,
  and uv is not installed on the dev machine. A stdlib + PyYAML script works for users now. The 2.1 skeleton
  will wrap it.
- **Superpowers is installed as vendored skills, and a rules line replaces its session-start hook.**
  The plugin route can't be scripted from outside the agent. `PROMPTS.md` still names the plugin route as
  upstream's preferred way.
- **Kiro is reproduced from its public docs.** Kiro is a closed IDE. The commands are labelled as
  reproductions, and cc-sdd is listed as an alternative.
- **Spec Kit and BMAD are checked by dry run only on the dev machine.** uv is missing there, so a live
  install is left to machines that have the prerequisites. This is recorded in the validation report.
