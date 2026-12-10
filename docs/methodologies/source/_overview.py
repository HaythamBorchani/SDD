OVERVIEW = {
    "eyebrow": "SDD Bench · methodology dossiers · pinned December 2026",
    "title": "Spec-driven development methodologies",
    "lead": (
        "Nine spec-driven development methods and a no-spec control, each described as a method you can apply "
        "and as a template the benchmark can run with a fixed headless Claude Code."
    ),
    "evidence": [
        "No controlled, independent comparison of SDD tools exists yet. The only head-to-head numbers (Uvik, vendor-run, "
        "50 brownfield Python tickets) put the spec arms at 80–84% merged against 72% for no spec, inside or at the edge of a ±10-point noise band.",
        "Measured effects are about **ingredients**, not brands: explicit behavioural obligations cut failures by 47.2% in one "
        "72-participant experiment; per-line requirement citations enabled 86–88% automated hallucination detection; planning lifts Pass@1.",
        "Ingredients cut both ways: explicit obligations caused more regressions after a requirement change, and LLM-written context "
        "files tended to lower success while raising cost by over 20%.",
        "Heavy Markdown is the most consistent critique: one Spec Kit trial produced about 4,800 lines of Markdown for about 1,000 lines of "
        "code and about 5.5 hours of review.",
        "Vendors are trimming ceremony: Agent OS removed its implementation phase, BMAD v7 routes small work straight to one build skill, "
        "Kiro added a gate-free Quick Spec, Pocock calls his spec disposable.",
        "No published study runs more than one change on the same codebase, so the claimed benefit of living specs is unmeasured.",
        "Full evidence and citations: [the literature review](../research/reports/SDD%20methodologies%20literature%20review.md).",
    ],
    "shared_rules": [
        "Each arm is a template repo with the method's files vendored at the pinned version; nothing is fetched at run time and global installs are off.",
        "A method phase that expects fresh context runs as its own `claude -p` call; phases that need continuity run as one resumed session.",
        "Every human gate becomes a run boundary answered by one shared simulated stakeholder with the same hidden brief and one declared policy.",
        "Project facts (stack, test runner, conventions) are identical in content and delivered through each method's native channel.",
        "Skill and command prompts are never paraphrased; where a human-only UI is missing, a documented script stands in and the arm lists it.",
        "Every open-ended loop (Spec Kit converge, BMAD review repair, Pocock ticket loop) gets an explicit iteration cap.",
        "Hidden acceptance tests live outside every template, so no method's own validation can see them.",
    ],
    "excluded": [
        {"name": "Agent OS 3.0.0", "why": "v2.1 duplicates Spec Kit and Kiro; v3 is native plan mode plus a standards layer."},
        {"name": "Tessl", "why": "The spec-as-source Framework never left closed beta; the surviving registry plugin is an OpenSpec variant (possible ablation)."},
        {"name": "Google Conductor 0.4.1", "why": "Structurally the course/template pattern; no release since March 2026."},
        {"name": "Harper Reed's workflow", "why": "Near-duplicate of the Anthropic baseline plus a prompt plan."},
        {"name": "cc-sdd, spec-workflow-mcp", "why": "Kiro clones; cc-sdd is acceptable only as the implementation of the Kiro arm."},
        {"name": "BMAD v6.12 classic", "why": "Superseded by v7 and too interactive for faithful headless runs; a separate arm only to match older literature."},
        {"name": "Pocock's Ralph-era workflow", "why": "Retired by its author in favour of the v1.x skills."},
    ],
    "sources_note": (
        "Every statement here comes from the research notes and reports in `docs/research/`, which cite a URL for each claim. "
        "Figures flagged there as unverified (single-source or snippet-only) are marked as such in the dossiers."
    ),
}
