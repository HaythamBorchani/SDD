# DeepLearning.AI course template: prompt sheet

Constitution → feature spec → clarify → approve plan → tests first → implement → validate → changelog and PR.
Dossier: [docs/methodologies/dlai-template.md](../../docs/methodologies/dlai-template.md).
The full sheet, one prompt per course lesson, is installed as `prompts.md` in your repo.

```bash
python methodologies/instantiate.py dlai-template <your-repo> [--agent opencode]
```

Copies the template at tag `dlai-template-v1` of this repository: `AGENTS.md`, template `specs/`, four skills,
`prompts.md`, `backlog/` and `CHANGELOG.md`. It adds `CLAUDE.md` imports for Claude Code, or `opencode.json`
for OpenCode. Run it from a clone of SDD Bench that has the tag (`git fetch --tags`).

## 1. Constitution

> We are building <one-sentence description>. Use the constitution skill to create specs/mission.md,
> specs/tech-stack.md and specs/roadmap.md. The roadmap must be split into very small phases of work.
> Ask me your questions first and wait for my answers before writing any file.

## 2. Feature spec

> Use the feature-spec skill on the next phase in specs/roadmap.md.

## 3. Clarify

> Use the clarify-spec skill on specs/<feature-folder>.

Then: *"Record my answers in the Clarifications table. If all questions are answered, mark requirements.md as approved."*

## 4. Plan review

> Read AGENTS.md and review specs/<feature-folder>/plan.md. Add open questions. Don't write code yet.

## 5. Tests first

> The plan is approved. Follow the feature workflow in AGENTS.md: tests first, then implement task group by task group.

## 6. Implement

> Implement the remaining task groups.

## 7. Validate

> Run every check in validation.md and report using its report format, including the coverage table.

## 8. Changelog and PR

> Use the changelog skill, then open the PR. Don't merge it.
