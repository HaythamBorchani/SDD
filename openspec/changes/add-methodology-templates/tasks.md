## 1. Install command

- [x] 1.1 Write tests in `tests/test_instantiate.py`: unknown id, dry run writes nothing, authored copy, OpenCode paths, conflict without/with force, missing prerequisite, pinned git fetch from a local fixture repo; run them and confirm they fail
- [x] 1.2 Implement `methodologies/instantiate.py` (load + validate meta.yaml, resolve placeholders, plan, check, execute, print next step) until the tests pass

## 2. Methodology folders

- [ ] 2.1 Write tests in `tests/test_methodology_folders.py`: every dossier id has a folder, every meta.yaml validates, every phase has a PROMPTS.md section; run them and confirm they fail
- [ ] 2.2 Authored-template methods: kiro, anthropic, no-spec (meta.yaml, PROMPTS.md, template/)
- [ ] 2.3 Git-fetch methods: pocock, superpowers, prp, dlai-template (meta.yaml, PROMPTS.md, adapters)
- [ ] 2.4 Installer methods: spec-kit, openspec, bmad (meta.yaml, PROMPTS.md)
- [ ] 2.5 `methodologies/README.md` with the method table

## 3. Verify for real

- [ ] 3.1 Install every method whose prerequisites exist on the dev machine into a temp folder for each agent; dry-run the others; record results in the PR

## 4. Docs, changelog, roadmap

- [ ] 4.1 Link templates and prompt sheets from each dossier and from the hub; render README and PROMPTS pages
- [ ] 4.2 Add roadmap row 1.4b, CHANGELOG entry, README pointer
