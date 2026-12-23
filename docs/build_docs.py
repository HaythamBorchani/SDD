"""Build the owner's review hub: docs/index.html plus HTML versions of every project document.

Run:  python docs/build_docs.py   (standard library only; also rebuilds docs/methodologies/)
Markdown files stay the source of truth; the HTML under docs/pages/ is generated.
"""

from __future__ import annotations

import html
import os
import re
import runpy
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DOCS = REPO / "docs"
PAGES = DOCS / "pages"
CSS = DOCS / "methodologies" / "assets" / "doc.css"
GITHUB = "https://github.com/HaythamBorchani/SDD/blob/main/"
TAG_URL = "https://github.com/HaythamBorchani/SDD/blob/dlai-template-v1/"

SOURCES = [
    "specs/mission.md", "specs/tech-stack.md", "specs/roadmap.md", "AGENTS.md", "CHANGELOG.md",
    *sorted(str(p.relative_to(REPO)).replace("\\", "/") for p in (DOCS / "decisions").glob("*.md")),
    "docs/harness/harness-options.md",
    "docs/protocol.md",
    "docs/pilot.md",
    *sorted(str(p.relative_to(REPO)).replace("\\", "/") for p in (DOCS / "research").rglob("*.md")),
    "methodologies/README.md",
    *sorted(str(p.relative_to(REPO)).replace("\\", "/") for p in (REPO / "backlog").glob("2*.md")),
    *sorted(str(p.relative_to(REPO)).replace("\\", "/") for p in (REPO / "methodologies").glob("*/PROMPTS.md")),
]


def page_name(src: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", src.lower().removesuffix(".md")).strip("-") + ".html"


def build_map() -> dict[Path, Path]:
    mapping = {(REPO / s).resolve(): PAGES / page_name(s) for s in SOURCES}
    meth = DOCS / "methodologies"
    for md in meth.glob("*.md"):
        target = meth / "index.html" if md.name == "README.md" else meth / "html" / (md.stem + ".html")
        mapping[md.resolve()] = target
    return mapping


# ---------- Markdown → HTML (the subset our documents use) ----------

def inline(text: str, src: Path, mapping: dict[Path, Path], out: Path) -> str:
    parts = re.split(r"(`[^`]+`)", text)
    res = []
    for part in parts:
        if len(part) > 1 and part.startswith("`") and part.endswith("`"):
            res.append(f"<code>{html.escape(part[1:-1])}</code>")
            continue
        s = html.escape(part, quote=False)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
        s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{link(m.group(2), src, mapping, out)}">{m.group(1)}</a>', s)
        res.append(s)
    return "".join(res)


def link(url: str, src: Path, mapping: dict[Path, Path], out: Path) -> str:
    url = html.unescape(url)
    if re.match(r"^[a-z]+:", url) or url.startswith("#"):
        return html.escape(url)
    path, _, frag = url.partition("#")
    target = (src.parent / path.replace("%20", " ")).resolve()
    dest = mapping.get(target, target)
    if not dest.exists() and target.is_relative_to(REPO):
        # Files removed since the DLAI template era still live at its tag.
        return html.escape(TAG_URL + str(target.relative_to(REPO)).replace("\\", "/") + (f"#{frag}" if frag else ""))
    if not dest.resolve().is_relative_to(DOCS) and target.is_relative_to(REPO):
        # The published site is docs/ only; other repo files open on GitHub.
        return html.escape(GITHUB + str(target.relative_to(REPO)).replace("\\", "/").replace(" ", "%20") + (f"#{frag}" if frag else ""))
    rel = os.path.relpath(dest, out.parent).replace("\\", "/").replace(" ", "%20")
    return html.escape(rel + (f"#{frag}" if frag else ""))


def md_to_html(text: str, src: Path, mapping: dict[Path, Path], out: Path) -> str:
    il = lambda t: inline(t, src, mapping, out)
    lines = text.replace("\r\n", "\n").split("\n")
    res: list[str] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("<!--"):
            while i < len(lines) and "-->" not in lines[i]:
                i += 1
            i += 1
            continue
        if line.startswith("```"):
            i += 1
            code = []
            while i < len(lines) and not lines[i].startswith("```"):
                code.append(lines[i])
                i += 1
            res.append(f"<pre><code>{html.escape(chr(10).join(code))}</code></pre>")
            i += 1
            continue
        m = re.match(r"^(#{1,6})\s+(.*)", line)
        if m:
            level, title = len(m.group(1)), m.group(2)
            anchor = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
            res.append(f'<h{level} id="{anchor}">{il(title)}</h{level}>')
            i += 1
            continue
        if line.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|?\s*$", lines[i + 1]):
            cells = lambda row: [c.strip() for c in re.split(r"(?<!\\)\|", row.strip().strip("|"))]
            head = cells(line)
            i += 2
            body = []
            while i < len(lines) and lines[i].startswith("|"):
                body.append(cells(lines[i]))
                i += 1
            res.append('<div class="scroll"><table><thead><tr>' + "".join(f"<th>{il(h)}</th>" for h in head) + "</tr></thead><tbody>"
                       + "".join("<tr>" + "".join(f"<td>{il(c.replace(chr(92) + '|', '|'))}</td>" for c in r) + "</tr>" for r in body)
                       + "</tbody></table></div>")
            continue
        if re.match(r"^\s*([-*]|\d+\.)\s+", line):
            items, i = collect_list(lines, i)
            res.append(render_list(items, il))
            continue
        if line.startswith(">"):
            quote = []
            while i < len(lines) and lines[i].startswith(">"):
                quote.append(lines[i].lstrip("> ").rstrip())
                i += 1
            res.append("<blockquote>" + "<br>".join(il(q) for q in quote) + "</blockquote>")
            continue
        if re.match(r"^\s*---+\s*$", line):
            res.append("<hr>")
            i += 1
            continue
        if not line.strip():
            i += 1
            continue
        para = [line.strip()]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#|```|\||>|\s*([-*]|\d+\.)\s)", lines[i]):
            para.append(lines[i].strip())
            i += 1
        res.append(f"<p>{il(' '.join(para))}</p>")
    return "\n".join(res)


def collect_list(lines: list[str], i: int) -> tuple[list[tuple[int, bool, str]], int]:
    items = []
    while i < len(lines):
        m = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)", lines[i])
        if m:
            items.append((len(m.group(1)), m.group(2)[0].isdigit(), m.group(3)))
        elif lines[i].strip() and lines[i].startswith("  ") and items:
            ind, num, t = items[-1]
            items[-1] = (ind, num, t + " " + lines[i].strip())
        else:
            break
        i += 1
    return items, i


def render_list(items: list[tuple[int, bool, str]], il) -> str:
    out, stack = [], []
    for indent, numbered, text in items:
        while stack and indent < stack[-1][0]:
            out.append(f"</li></{stack.pop()[1]}>")
        if not stack or indent > stack[-1][0]:
            tag = "ol" if numbered else "ul"
            stack.append((indent, tag))
            out.append(f"<{tag}><li>")
        else:
            out.append("</li><li>")
        out.append(il(text))
    while stack:
        out.append(f"</li></{stack.pop()[1]}>")
    return "".join(out)


def shell(title: str, body: str, out: Path, crumbs: str = "") -> str:
    css = os.path.relpath(CSS, out.parent).replace("\\", "/")
    hub = os.path.relpath(DOCS / "index.html", out.parent).replace("\\", "/")
    return ("<!DOCTYPE html>\n<html lang=\"en\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">"
            f"<title>{html.escape(title)}</title><link rel=\"stylesheet\" href=\"{css}\"></head><body>"
            f'<nav class="top"><a class="home" href="{hub}">SDD Bench hub</a>{crumbs}</nav>'
            f'<div class="layout single"><main class="prose">{body}</main></div></body></html>\n')


# ---------- hub ----------

def roadmap_rows() -> list[tuple[str, str, str]]:
    rows = []
    for line in (REPO / "specs/roadmap.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\|\s*(\d\.\d)\s*\|\s*(.*?)\s*\|\s*(done|current|review|planned|idea)\s*\|", line)
        if m:
            rows.append(m.groups())
    return rows


def hub(mapping: dict[Path, Path]) -> str:
    out = DOCS / "index.html"
    rel = lambda p: os.path.relpath(mapping.get((REPO / p).resolve(), REPO / p), DOCS).replace("\\", "/").replace(" ", "%20")
    rows = roadmap_rows()
    cur = [r for r in rows if r[2] == "current"]
    status_cls = {"done": "s-done", "current": "s-current", "review": "s-review", "planned": "s-planned", "idea": "s-planned"}
    road = "".join(
        f'<tr><td>{o}</td><td>{inline(f, REPO / "specs/roadmap.md", mapping, out)}</td><td><span class="pill {status_cls[s]}">{s}</span></td></tr>'
        for o, f, s in rows)
    decisions = sorted((DOCS / "decisions").glob("*.md"), reverse=True)
    dec_items = "".join(
        f'<li><a href="{rel(str(d.relative_to(REPO)))}">{html.escape(d.read_text(encoding="utf-8").splitlines()[0].lstrip("# "))}</a> '
        f'<span class="muted">{d.name[:10]}</span></li>' for d in decisions)
    notes = sorted((DOCS / "research" / "research_notes").rglob("*.md"))
    note_items = "".join(f'<li><a href="{rel(str(n.relative_to(REPO)))}">{html.escape(n.parent.name)} · {html.escape(n.stem.replace("_", " "))}</a></li>' for n in notes)
    body = f"""
<header class="hero c-baseline"><p class="eyebrow">SDD Bench · review hub</p><h1>Spec-driven development benchmark</h1>
<p class="tagline">Everything the project has produced, in one place. Each link opens an HTML page; source files are linked from each page.</p></header>
<div class="layout single"><main>
<section><h2>Now</h2>
<div class="callout"><strong>Current roadmap row:</strong> {' · '.join(inline(c[0] + ' ' + c[1], REPO / 'specs/roadmap.md', mapping, out) for c in cur) or 'none'}</div>
<h3>Waiting on the owner</h3><ul>
<li><strong>Install Docker Desktop</strong> (Linux containers): the benchmark harness runs every trial in a container, and Docker is not installed on this machine (roadmap 2.0).</li>
<li><strong>Run <code>claude setup-token</code></strong> once and keep the token in a local environment variable: benchmark runs use your Claude Code plan, and you launch each batch (roadmap 2.0, <a href="{rel('docs/decisions/2026-12-11-agent-billing.md')}">decision</a>).</li>
<li>Review and merge open pull requests.</li></ul></section>

<section><h2>Decisions</h2><ul>{dec_items}</ul></section>

<section><h2>Roadmap</h2><table><thead><tr><th>#</th><th>Item</th><th>Status</th></tr></thead><tbody>{road}</tbody></table>
<p><a href="{rel('specs/roadmap.md')}">Full roadmap</a></p></section>

<section><h2>Documents</h2><div class="cards">
<div class="card c-ceremonial"><span class="eyebrow">Methods</span><a class="title" href="methodologies/index.html">Methodology dossiers</a><span>Ten SDD methods and a no-spec control: workflow, artifacts, gates, how to run each headless.</span><span class="cardlinks"><a href="methodologies/slides/index.html">overview slides</a></span></div>
<div class="card c-ceremonial"><span class="eyebrow">Use</span><a class="title" href="{rel('methodologies/README.md')}">Ready-to-use templates</a><span>Install any method into your repo at its pinned version with one command, then follow its prompt sheet.</span><span class="cardlinks"><a href="{rel('methodologies/kiro/PROMPTS.md')}">example: Kiro prompts</a></span></div>
<div class="card c-anchored"><span class="eyebrow">Research</span><a class="title" href="{rel('docs/research/reports/SDD methodologies literature review.md')}">Literature review</a><span>The SDD methods as of December 2026, pinned versions, taxonomy, evidence, recommended benchmark arms.</span></div>
<div class="card c-anchored"><span class="eyebrow">Research</span><a class="title" href="{rel('docs/research/reports/Evaluating SDD methodologies.md')}">How to evaluate SDD methods</a><span>Task design, metrics, simulated stakeholder, statistics, threats to validity, recommended protocol.</span></div>
<div class="card c-execution"><span class="eyebrow">Protocol</span><a class="title" href="{rel('docs/protocol.md')}">Evaluation protocol</a><span>How every benchmark runs: fixed conditions, tasks, simulated stakeholder, metrics, analysis, stages and budget.</span></div>
<div class="card c-execution"><span class="eyebrow">Run</span><a class="title" href="{rel('docs/pilot.md')}">Pilot on your Claude Code plan</a><span>Docker-free smoke test of Spec Kit, OpenSpec and no-spec on one task: setup, folder check (<code>sddbench validate</code>), commands, safety, how to read the report.</span></div>
<div class="card c-anchored"><span class="eyebrow">Research</span><a class="title" href="{rel('docs/research/2026-12-13-benchmark-cost-options.md')}">Least-costly ways to run the benchmark</a><span>Eighteen cost options ranked by savings and validity (open-weight APIs, self-hosting, free tiers), plan sizing, and the recommended $0-marginal path.</span><span class="cardlinks"><a href="cost-options.html">explained visually</a></span></div>
<div class="card c-execution"><span class="eyebrow">Harness</span><a class="title" href="{rel('docs/harness/harness-options.md')}">Benchmark harness options</a><span>Harbor, Inspect AI, a custom Agent SDK runner and the chosen hybrid, against ten needs.</span></div>
<div class="card c-anchored"><span class="eyebrow">Ideas</span><a class="title" href="feature-ideas.html">Feature ideas without the full harness</a><span>14 cheaper ways to get evidence, plus library and guardrail features, rated and with a recommendation. For review, not planned.</span><span class="cardlinks"><a href="{rel('backlog/2026-12-13-feature-ideas.md')}">full note</a></span></div>
<div class="card c-baseline"><span class="eyebrow">Constitution</span><a class="title" href="{rel('specs/mission.md')}">Mission</a><span>Why the project exists, scope, principles.</span><span class="cardlinks"><a href="{rel('specs/tech-stack.md')}">tech stack</a> · <a href="{rel('specs/roadmap.md')}">roadmap</a></span></div>
<div class="card c-baseline"><span class="eyebrow">Process</span><a class="title" href="{rel('AGENTS.md')}">How the agent works</a><span>Autonomous OpenSpec workflow, skills, when the agent stops to ask.</span><span class="cardlinks"><a href="{rel('CHANGELOG.md')}">changelog</a></span></div>
</div></section>

<section><h2>Research notes</h2><p class="muted">The raw notes behind the two reports, one per researcher, every claim with a URL.</p><ul class="cols">{note_items}</ul></section>

<section><h2>Source</h2><ul>
<li>This site: <a href="https://haythamborchani.github.io/SDD/">haythamborchani.github.io/SDD</a> (GitHub Pages, from <code>docs/</code> on <code>main</code>)</li>
<li><a href="https://github.com/HaythamBorchani/SDD">GitHub repository</a> · <a href="https://github.com/HaythamBorchani/SDD/pulls">pull requests</a></li>
<li>DeepLearning.AI course template preserved at tag <a href="https://github.com/HaythamBorchani/SDD/tree/dlai-template-v1"><code>dlai-template-v1</code></a></li>
<li>Rebuild this hub: <code>python docs/build_docs.py</code></li></ul></section>
<footer>Generated by docs/build_docs.py. Edit the Markdown sources, then rebuild.</footer></main></div>"""
    css = os.path.relpath(CSS, DOCS).replace("\\", "/")
    return ("<!DOCTYPE html>\n<html lang=\"en\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">"
            f"<title>SDD Bench — review hub</title><link rel=\"stylesheet\" href=\"{css}\"></head><body>"
            '<nav class="top"><a class="home" href="index.html">SDD Bench hub</a><a href="methodologies/index.html">Methods</a>'
            f'<a href="{rel("methodologies/README.md")}">Templates</a>'
            f'<a href="{rel("docs/research/reports/SDD methodologies literature review.md")}">Literature review</a>'
            f'<a href="{rel("docs/research/reports/Evaluating SDD methodologies.md")}">Evaluation</a>'
            f'<a href="{rel("docs/harness/harness-options.md")}">Harness</a><a href="{rel("specs/roadmap.md")}">Roadmap</a></nav>'
            f"{body}</body></html>\n")


def main() -> None:
    runpy.run_path(str(DOCS / "methodologies" / "build.py"), run_name="__main__")
    PAGES.mkdir(exist_ok=True)
    for old in PAGES.glob("*.html"):
        old.unlink()
    mapping = build_map()
    for s in SOURCES:
        src = (REPO / s).resolve()
        out = mapping[src]
        text = src.read_text(encoding="utf-8")
        m = re.search(r"^#\s+(.*)", text, re.M)
        title = m.group(1) if m else s
        source_link = f'<p class="muted">Source: <a href="{GITHUB}{s.replace(" ", "%20")}">{html.escape(s)}</a> (on GitHub)</p>'
        out.write_text(shell(title, source_link + md_to_html(text, src, mapping, out), out), encoding="utf-8")
    (DOCS / "index.html").write_text(hub(mapping), encoding="utf-8")
    print(f"Hub built: {len(SOURCES)} pages + docs/index.html")


if __name__ == "__main__":
    main()
