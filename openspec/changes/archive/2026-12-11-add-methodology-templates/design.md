# Design: ready-to-use methodology templates

## Context

The dossiers in `docs/methodologies/` already list, for each method, the pinned version, the install commands,
the phases and the files a benchmark template would hold. This change turns that into data plus one script.
Dev machine: Windows 11, Python 3.11, PyYAML, git, gh and Node 24 are present; uv and Docker are not.

## Layout

```
methodologies/
├── README.md               table: method, kind of install, one-line command, links
├── instantiate.py          the install command (stdlib + PyYAML)
└── <id>/
    ├── meta.yaml           the method as data (schema below)
    ├── PROMPTS.md          one section per phase: prompt, output, what you check
    └── template/           authored files only (absent when upstream installs everything)
```

## meta.yaml schema

```yaml
id: kiro                        # must equal the folder name and the dossier id
name: Kiro spec workflow
dossier: docs/methodologies/kiro.md
upstream:
  source: https://kiro.dev/docs/specs/
  version: kiro.dev docs snapshot 2026-12-10
  licence: n/a (reproduction from public docs)
  checked: 2026-12-11
prerequisites:                  # executables looked up on PATH before anything runs
  - {tool: git, install: "https://git-scm.com/downloads"}
install:                        # executed in order; every step is planned before any runs
  - copy: {from: rules.md, to: "{rules_file}"}          # from template/
  - copy: {from: commands/, to: "{commands_dir}/"}      # trailing slash = directory
  - git:  {repo: https://github.com/o/r, ref: <tag|sha>,
           paths: [{from: skills/x/, to: "{skills_dir}/x/"}]}
  - run:  {argv: [openspec, init, --tools, "{agent}"], env: {OPENSPEC_TELEMETRY: "0"}}
phases:
  - {name: Requirements, prompt: "/spec-requirements <feature>", gate: "Every criterion is a testable EARS rule"}
next: "Fill in .kiro/steering/*.md, then run /spec-requirements <feature>."
```

Placeholders resolved per agent:

| Placeholder      | claude            | opencode            |
|------------------|-------------------|---------------------|
| `{agent}`        | `claude`          | `opencode`          |
| `{rules_file}`   | `CLAUDE.md`       | `AGENTS.md`         |
| `{skills_dir}`   | `.claude/skills`  | `.opencode/skills`  |
| `{commands_dir}` | `.claude/commands`| `.opencode/command` |
| `{skills_agent}` | `claude-code`     | `opencode`          |

`{skills_agent}` is the agent name the `skills` CLI expects (used by BMAD's installer). `{this_repo}` is the
SDD Bench clone holding the script, used to fetch the DLAI template from its local tag. The repository is
private, so a GitHub URL would fail for other users.

A step may carry `agents: [claude]` to run for one agent only (for example the DLAI `CLAUDE.md` adapter).

## Decisions

1. **YAML, as in `tech-stack.md`.** PyYAML is already in the stack. Validation is a small function in the
   script. Pydantic models come with the 2.1 package, and they will replace that function without changing
   the files.
2. **Plan, then act.** The script first builds the ordered list of actions: commands to run, and files to
   write with their source. Upstream git files are fetched into a temporary folder while planning, so their
   exact file list is known. Missing tools, conflicts and invalid descriptions fail the whole install before
   the first write. Steps then run in the order declared. Upstream `run` installers manage their own files,
   so the conflict check can't cover what they write. This is accepted: they are the upstream's own
   supported route.
3. **Shallow fetch by ref.** `git init` → `git fetch --depth 1 <repo> <ref>` → `git checkout FETCH_HEAD`
   into a temporary folder. This works for tags and full commit SHAs on GitHub, and for local fixture repos
   in tests (with `uploadpack.allowReachableSHA1InWant`, not needed for tags).
4. **No vendoring.** Upstream files are fetched at install time, so this repo holds only authored files.
   BMAD's unclear licence never enters the repo.
5. **Superpowers without its hook.** Its `session-start` hook injects `using-superpowers`. The rules file we
   copy tells the agent to read that skill at the start of every task. This is recorded as a deviation in
   `meta.yaml`.
6. **Kiro commands are reproductions.** They are written from kiro.dev docs, with EARS templates, and each
   file says so in its header comment. cc-sdd is named as the ready-made alternative.
7. **DLAI fetched from this repo's tag.** `dlai-template-v1` is pushed to origin. The skills go to
   `{skills_dir}`. A `CLAUDE.md` adapter importing `AGENTS.md` and the specs is added for Claude Code only.
8. **OpenSpec and Spec Kit use their own `init`.** BMAD uses `npx skills add`, as its docs say. These are
   `run` steps with the agent placeholder.

## Risks

- Upstream installers change flags between versions. Mitigation: the pin is in the command (`@2.3.0`,
  `@v1.5.0`, `#v7.2.1`), and `checked:` records when it was last verified.
- The `npx skills` CLI may prompt interactively. Mitigation: `-y` is passed, and the prompt sheet documents
  the manual route.
- OpenCode paths for skills and commands may differ by OpenCode version. Mitigation: the table above sits in
  one place in the script.

## Verification (2026-12-11, dev machine)

| Method | claude | opencode | Note |
|--------|--------|----------|------|
| kiro, anthropic, no-spec | installed | installed | authored files |
| pocock, superpowers, prp | installed | installed | fetched at pinned ref from GitHub |
| dlai-template | installed | installed | fetched from the local tag (first try exposed the unresolved `{this_repo}`, fixed with a test) |
| openspec | installed | installed | `openspec init` 2.3.0 |
| bmad | refused: uv missing | refused | `npx skills add …#v7.2.1` run by hand: installs the skills |
| spec-kit | refused: uvx missing | refused | dry run only |

Re-running an install without `--force` is refused (exit 1); with `--force` it succeeds.

## Open questions

None blocking. They are recorded as assumptions in the proposal.
