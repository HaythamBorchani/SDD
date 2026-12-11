# Prompts

The workflow is autonomous (see `AGENTS.md`), so a single prompt usually starts a whole roadmap item.

**Do the next roadmap item**
> Continue with the current row in specs/roadmap.md, following AGENTS.md.

**Do a specific change**
> Following AGENTS.md, implement this as an OpenSpec change: <what you want>.

**Change course**
> <New information or decision>. Update the open change (openspec-update-change) and the roadmap if needed, then continue.

**Revise the constitution**
> Use the constitution skill to update specs/<file>.md: <what changes and why>.

**Review before merging**
> Review the open pull request against its OpenSpec change and the tech-stack rules. Fix what you find, then update the hub.

**Rebuild the hub**
> Run python docs/build_docs.py and check that docs/index.html links work.

The DeepLearning.AI course prompts this file used to hold are preserved at the tag `dlai-template-v1`.
