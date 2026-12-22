# Methodology templates

Every methodology from the [dossiers](../docs/methodologies/README.md), packaged so you can install it into
your own repository at a pinned version.

```bash
python methodologies/instantiate.py --list
python methodologies/instantiate.py <method> <your-repo> [--agent claude|opencode] [--dry-run] [--force]
```

Needs Python 3.11+ with PyYAML (`pip install pyyaml`), plus the tools each method lists. The command checks
everything first and writes nothing if a tool is missing or a file would be overwritten (`--force` to allow).
Then follow the method's prompt sheet.

| Method | How it installs | Pin | Needs | Prompt sheet |
|--------|-----------------|-----|-------|--------------|
| `spec-kit` | upstream `specify init` | v1.5.0 | uv, git | [PROMPTS](spec-kit/PROMPTS.md) |
| `kiro` | files written here (reproduction of kiro.dev docs) | docs 2026-12-10 | — | [PROMPTS](kiro/PROMPTS.md) |
| `bmad` | upstream skills via `npx skills add` | v7.2.1 | Node 22+, uv, git | [PROMPTS](bmad/PROMPTS.md) |
| `openspec` | upstream `openspec init` | v2.3.0 | openspec CLI | [PROMPTS](openspec/PROMPTS.md) |
| `pocock` | 15 skills fetched from git | de544d8 | git | [PROMPTS](pocock/PROMPTS.md) |
| `dlai-template` | this repo's tag, plus a CLAUDE.md adapter | dlai-template-v1 | git | [PROMPTS](dlai-template/PROMPTS.md) |
| `superpowers` | skills fetched from git, plus a rules file | v7.0.2 | git | [PROMPTS](superpowers/PROMPTS.md) |
| `prp` | commands and templates fetched from git | a2d84b0 | git | [PROMPTS](prp/PROMPTS.md) |
| `anthropic` | files written here (interview, build, review) | page 2026-12-10 | — | [PROMPTS](anthropic/PROMPTS.md) |
| `aidlc` | upstream `aidlc config` (Classic profile) | v2.12.0 | aidlc CLI, git | [PROMPTS](aidlc/PROMPTS.md) |
| `no-spec` | a rules file with project facts only | — | — | [PROMPTS](no-spec/PROMPTS.md) |

Where files go:

| | Claude Code (default) | OpenCode (`--agent opencode`) |
|-|-|-|
| Rules file | `CLAUDE.md` | `AGENTS.md` |
| Skills | `.claude/skills/` | `.opencode/skills/` |
| Commands | `.claude/commands/` | `.opencode/command/` |

## How a folder is built

- `meta.yaml`: upstream source, pin, licence, prerequisites, install steps (`copy`, `git`, `run`) and the
  phases with their prompt and gate.
- `PROMPTS.md`: one section per phase, with the prompt to paste and what you check.
- `template/`: only the files SDD Bench writes itself. Upstream files are fetched at the pinned ref at install
  time, never copied into this repository.

To add a method, create `methodologies/<id>/` with these files and run `python -m pytest tests`.
