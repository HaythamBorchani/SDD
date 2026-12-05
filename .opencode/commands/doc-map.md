---
description: Map the project's packages and methodology topics before writing any documentation
---
Build the documentation map for this repository. Scope (optional): $ARGUMENTS

You only read files and write one file: `docs/doc-map.md`. Change nothing else.

## Packages

1. Find every package: each folder with its own manifest (`package.json`, `pyproject.toml`,
   `Cargo.toml`, `go.mod`, `*.csproj`, `pom.xml`…), and the workspace file that lists them
   (`pnpm-workspace.yaml`, `package.json` "workspaces", `[tool.uv.workspace]`, Cargo `[workspace]`, `go.work`…).
   If a scope is given, keep only what it names or contains.
2. For each package, read its manifest and record: name, path, one-line purpose (from its README,
   manifest description or main entry point), internal dependencies (other packages of this repo),
   and its main external dependencies with the version range from the manifest.
3. Sort packages in **dependency order**: packages that depend on no other internal package come first.
   Report any dependency cycle explicitly instead of hiding it.

## Methodology topics

4. Find how the project works, not just what it contains. Look at: process files (`AGENTS.md`,
   `CONTRIBUTING.md`, `specs/`, `.agents/skills/`, `prompts.md`, ADRs or design notes, `backlog/`),
   automation (CI workflows, `Makefile`, scripts, task runners), and code that chains several packages
   into a pipeline or workflow.
5. Propose one **topic** per process or approach a newcomer must understand, for example: the development
   workflow, the data or build pipeline, the release process, the testing strategy, an algorithm that spans
   several packages. For each topic record: slug, one-line question it answers, source files, packages involved.
   Prefer a few complete topics to many thin ones.

## Shared

6. Collect a **glossary**: terms that appear in more than one package or process file, with the name
   used most and any synonyms to avoid.
7. Write `docs/doc-map.md`, replacing any previous map, with these sections:
   - `## Packages`: table `Order | Package | Path | Purpose | Internal deps | Doc`
     (Doc links to `packages/<package>.md`, or says "missing").
   - `## Dependency graph`: a Mermaid `graph TD` of internal dependencies only.
   - `## Shared external dependencies`: external packages used by two or more packages, with each
     package's version range; flag differing ranges.
   - `## Methodology topics`: table `Topic | Question it answers | Sources | Packages involved | Doc`
     (Doc links to `methodology/<topic>.md`, or says "missing").
   - `## Glossary`: `Term | Meaning | Avoid`.
   - `## Open questions`: anything unclear, and every place where the process files and the code disagree.

Use only facts you read in the files. Where something is unclear, write "unknown".

Finish with the number of packages and topics found, the order you propose for documenting them,
and any cycles, version conflicts or process/code disagreements.
