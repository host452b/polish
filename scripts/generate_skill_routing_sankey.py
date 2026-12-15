#!/usr/bin/env python3
"""Build the README preview, complete routing diagram and offline explorer."""

import csv
import json
from html import escape
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
DOCS = ROOT / "docs"
OUT_SVG = DOCS / "assets/skill-routing-sankey.svg"
PREVIEW = DOCS / "assets/skill-routing-preview.svg"
OUT_HTML = DOCS / "skill-routing.html"
TEMPLATE = Path(__file__).with_name("skill-routing.template.html")
VERSION = json.loads((ROOT / ".codex-plugin/plugin.json").read_text())["version"]
LEGACY = {
    "project-bug-hunting": "find-a-bug/references/repository-sweep.md",
    "session-ketchup": "i-have-adhd-actionable-output/references/current-session.md",
    "superpowers-verification-before-completion": "before-git-push/references/verification.md",
    "superpowers-writing-skills": "auditing-agent-skills/references/pressure-testing/guide.md",
}
# Lower bounds are inclusive. Zero has no flow. These bins describe allocation only.
BANDS = [(0, "#ca4949", "<10%"), (10, "#df782b", "10–<15%"),
         (15, "#c79a12", "15–<20%"), (20, "#80a937", "20–<30%"),
         (30, "#008567", "≥30%")]


def load_catalog():
    with (DOCS / "skill-routing.csv").open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    names = {r["name"] for r in rows}
    disk = {p.parent.name for p in SKILLS_DIR.glob("*/SKILL.md")}
    if len(rows) != len(names) or names != disk - LEGACY.keys() or not LEGACY.keys() <= disk:
        raise ValueError("Each current workflow needs one row. Exclude legacy names.")
    for r in rows:
        if None in r or not all(r.values()) or r["other"] not in names - {r["name"]}:
            raise ValueError(f"Check fields and alternative for {r['name']}")
        r["demo"] = int(r["demo"])
        folder = SKILLS_DIR / r["name"]
        agent = yaml.safe_load((folder / "agents/openai.yaml").read_text(encoding="utf-8"))
        r["manual"] = not agent.get("policy", {}).get("allow_implicit_invocation", True)
        r["description"] = yaml.safe_load((folder / "SKILL.md").read_text(
            encoding="utf-8").split("---", 2)[1])["description"].strip()
        r["legacy"] = [key for key, target in LEGACY.items() if target.split("/")[0] == r["name"]]
    return rows


def allocate(rows, counts=None):
    """Accept a complete mapping of nonnegative integer counts, one primary skill per task."""
    if counts is None:
        counts = {r["name"]: r["demo"] for r in rows}
    if counts.keys() != {r["name"] for r in rows}:
        raise ValueError("Supply exactly one count for every current skill")
    if any(type(n) is not int or not 0 <= n <= 999999 for n in counts.values()):
        raise ValueError("Counts must be integers from 0 through 999999")
    groups = {}
    for item in rows:
        groups.setdefault(item["domain"], []).append(dict(item, count=counts[item["name"]]))
    for group in groups.values():
        total = sum(r["count"] for r in group)
        for r in group:
            r["total"] = total
            r["pct"] = 100 * r["count"] / total if total else None
    return groups


def color(pct):
    if not pct:
        return "#a1a9b3"
    return next(c for lower, c, _ in reversed(BANDS) if pct >= lower)


def label(pct):
    if pct is None:
        return "—"
    if 0 < pct < 0.1:
        return "<0.1%"
    return f"{pct:.1f}".removesuffix(".0") + "%"


def chart_height(group):
    return 70 + 48 * len(group)


def chart(group, interactive=False):
    """Stack the same task counts at the domain and scope exits. Preserve lane widths."""
    total = group[0]["total"]
    unit = min(164 / max(1, total), 34 / max(1, max(r["count"] for r in group)))
    mid = chart_height(group) / 2 + 8
    left = mid - total * unit / 2
    out = []

    def text(x, y, content, attrs=""):
        out.append(f'<text x="{x}" y="{y}" {attrs}>{escape(str(content))}</text>')

    text(20, 26, "大类", 'class="small"')
    text(233, 26, "作用域", 'class="small"')
    text(538, 26, "主技能", 'class="small"')
    text(913, 26, "任务数", 'class="small" text-anchor="end"')
    text(1025, 26, "类内占比", 'class="small" text-anchor="end"')
    text(20, mid - 5, group[0]["domain"], 'font-weight="700"')
    text(20, mid + 18, f"{total} 项", 'class="rootCount small"')
    out.append(f'<rect class="rootBar" x="126" y="{left}" width="7" height="{total*unit}" fill="#28455b"/>')
    scopes = {}
    for i, row in enumerate(group):
        scopes.setdefault(row["scope"], []).append(i)
    if list(range(len(group))) != sum(scopes.values(), []):
        raise ValueError("Keep each scope together in the CSV")
    for scope, ids in scopes.items():
        center = 61 + 24 * (ids[0] + ids[-1])
        subtotal = sum(group[i]["count"] for i in ids)
        start = center - subtotal * unit / 2
        out.append(f'<g class="scope" data-mid="{center}">')
        text(233, center - 2, scope, 'font-weight="600"')
        text(233, center + 16, f"{subtotal} 项", 'class="scopeCount small"')
        for x in (219, 329):
            out.append(f'<rect class="scopeBar" x="{x}" y="{start}" width="5" height="{subtotal*unit}" fill="#7592a7"/>')
        for i in ids:
            r = group[i]
            w = r["count"] * unit
            a, b, y = left + w / 2, start + w / 2, 61 + 48 * i
            left += w
            start += w
            name = r["name"]
            ink = color(r["pct"])
            opt = 'role="button" tabindex="0"' if interactive else ""
            out.append(f'<g class="lane" data-name="{escape(name)}" data-y="{y}">')
            out.append(f'<title>{escape(r["problem"])}</title>')
            out.append(f'<rect class="hit" {opt} x="510" y="{y-20}" width="532" height="40" rx="6" fill="#f3f6fa"/>')
            out.append(f'<path d="M133 {a} C174 {a} 178 {b} 219 {b} M334 {b} C420 {b} 428 {y} 514 {y}" '
                       f'fill="none" stroke="{ink}" stroke-opacity=".64" stroke-width="{w}"/>')
            out.append(f'<rect class="mark" x="514" y="{y-12}" width="6" height="24" rx="3" fill="{ink}"/>')
            size = min(14, 435 / len(name))
            text(538, y + 5, name, f'class="mono" style="font-size:{size:.1f}px"')
            if r["manual"]:
                text(814, y + 5, "点名", 'class="small"')
            text(913, y + 5, r["count"], 'class="amount" text-anchor="end"')
            text(1025, y + 5, label(r["pct"]), 'class="pct" font-weight="700" text-anchor="end"')
            out.append('</g>')
        out.append('</g>')
    return "\n".join(out)


def render_svg(groups=None):
    if groups is None:
        groups = allocate(load_catalog())
    custom = any(r["count"] != r["demo"] for g in groups.values() for r in g)
    source = "自定义分配" if custom else "示例分配"
    height = 122 + sum(chart_height(g) for g in groups.values())
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1060 {height}" width="1060" height="{height}" '
           'role="img" aria-label="主技能分配，颜色表示类内任务占比">',
           '<style>text{font:16px system-ui,sans-serif;fill:#142f42}.mono{font:14px monospace}'
           '.small{font:13px system-ui,sans-serif;fill:#52647a}.pct{font-weight:700}</style>',
           '<rect width="100%" height="100%" rx="16" fill="white"/>',
           '<text x="20" y="38" style="font-size:24px;font-weight:700">任务如何分配到技能</text>',
           f'<text x="20" y="67" class="small">{source} · 每项任务只计一个主技能 · 颜色表示类内占比，线宽按各类独立缩放</text>']
    for i, (_, c, level) in enumerate(BANDS):
        x = 533 + i * 103
        out.append(f'<circle cx="{x}" cy="60" r="6" fill="{c}"/><text x="{x+12}" y="65" class="small">{escape(level)}</text>')
    top = 90
    for group in groups.values():
        out.append(f'<g transform="translate(0 {top})"><path stroke="#dde5ea" d="M18 0H1042"/>')
        out.extend([chart(group), '</g>'])
        top += chart_height(group)
    return "\n".join(out + ['</svg>\n'])


def render_html(groups):
    diagrams = []
    for domain, group in groups.items():
        h = chart_height(group)
        diagrams.append(f'<svg viewBox="0 0 1060 {h}" data-mid="{h/2+8}" aria-label="{escape(domain)}">'
                        f'{chart(group, True)}</svg>')
    rows = [r for group in groups.values() for r in group]
    data = {"rows": rows, "bands": BANDS, "version": VERSION,
            "custom": any(r["count"] != r["demo"] for r in rows)}
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    return TEMPLATE.read_text(encoding="utf-8").replace("<!--charts-->", "\n".join(diagrams)).replace(
        "/*catalog*/", payload)


DOMAIN_NAMES = {
    "缺陷与交付": "Debug and ship",
    "开发与设计": "Build and design",
    "写作与会话": "Write and resume",
    "智能体工程": "Agent engineering",
    "分析与协作": "Analysis and collaboration",
    "教学与视频": "Lessons and video",
}


def render_readme(groups):
    """Replace only the marked index. Keep hand-written examples and navigation."""
    start, end = "<!-- skill-index:start -->", "<!-- skill-index:end -->"
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    before, rest = text.split(start)
    _, after = rest.split(end)
    lines = []
    for domain, group in groups.items():
        lines += [f"### {DOMAIN_NAMES[domain]} · {domain}", "",
                  "| Scope 作用域 | Skill | 解决什么问题 · Task | 什么时候用 |", "| --- | --- | --- | --- |"]
        for r in group:
            name = r["name"]
            call = " · Manual 点名" if r["manual"] else ""
            lines.append(f"| {r['scope']} | [`{name}`](skills/{name}/SKILL.md){call} "
                         f"| {r['problem']}<br>{r['english']} | {r['trigger']} |")
        lines.append("")
    return before + start + "\n\n" + "\n".join(lines) + "\n" + end + after


def artifacts():
    groups = allocate(load_catalog())
    first = next(iter(groups))
    return {ROOT / "README.md": render_readme(groups), OUT_SVG: render_svg(groups),
            PREVIEW: render_svg({first: groups[first]}),
            OUT_HTML: render_html(groups)}


if __name__ == "__main__":
    for dest, body in artifacts().items():
        dest.write_text(body, encoding="utf-8")
        print(dest.relative_to(ROOT))
