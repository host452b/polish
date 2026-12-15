#!/usr/bin/env python3
"""Check skill metadata, standalone references, and the routing diagram. Requires PyYAML."""

import json
import re
from pathlib import Path
from xml.etree import ElementTree

import yaml

from generate_skill_routing_sankey import OUT_SVG, PORTFOLIO, ROOT, SKILLS_DIR, render_svg
from validate_superpowers_port import LINK_RE, markdown_without_fenced_code

# Keep the previous names available through the 0.9 transition.
LEGACY = {
    "project-bug-hunting": "find-a-bug/references/repository-sweep.md",
    "session-ketchup": "i-have-adhd-actionable-output/references/current-session.md",
    "superpowers-verification-before-completion": "before-git-push/references/verification.md",
    "superpowers-writing-skills": "auditing-agent-skills/references/pressure-testing/guide.md",
}
ON_DEMAND = {
    "beltsh-ai-video-generation",
    "superpowers-brainstorming",
    "superpowers-test-driven-development",
    "superpowers-using-git-worktrees",
}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def check_package_links(directory):
    directory = directory.resolve()
    for source in directory.rglob("*.md"):
        content = markdown_without_fenced_code(source.read_text(encoding="utf-8"))
        for link in LINK_RE.findall(content):
            target = link.split("#", 1)[0].strip("<>")
            if not target or "://" in target or target.startswith("mailto:"):
                continue
            path = (source.parent / target).resolve()
            check(path.is_relative_to(directory) and path.exists(), f"{source}: {link}")


def main():
    manifests = [json.loads((ROOT / f".{host}-plugin/plugin.json").read_text())
                 for host in ("codex", "cursor", "claude", "devin")]
    versions = {manifest["version"] for manifest in manifests}
    check(len(versions) == 1, f"Inconsistent versions: {versions}")
    for manifest in manifests:
        check(manifest["name"] == "polish", "Incorrect plugin name")
        check((ROOT / manifest.get("skills", "skills")).resolve() == SKILLS_DIR, "Incorrect skills path")
    market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
    check(any(p["name"] == "polish" and p["source"] == "./" for p in market["plugins"]), "Marketplace")
    for source in json.loads((ROOT / "upstream-sources.json").read_text())["sources"]:
        for item in source["entries"]:
            path = Path(item["local_path"])
            check(path.parts[:2] == ("skills", item["skill"]) and (ROOT / path).exists(), str(path))

    tags = {name: tag for domain in PORTFOLIO for group in domain["clusters"]
            for name, _, tag in group["skills"]}
    check({n for n, t in tags.items() if t == "OLD"} == set(LEGACY), "Legacy entries")
    check({n for n, t in tags.items() if t == "CALL"} == ON_DEMAND, "On-demand entries")
    svg = OUT_SVG.read_text(encoding="utf-8")
    ElementTree.fromstring(svg)
    check(svg == render_svg(), "Run scripts/generate_skill_routing_sankey.py")

    lengths = {}
    for skill in sorted(SKILLS_DIR.glob("*/SKILL.md")):
        directory = skill.parent
        name = directory.name
        text = skill.read_text(encoding="utf-8")
        meta = yaml.safe_load(text.split("---", 2)[1])
        agent = yaml.safe_load((directory / "agents/openai.yaml").read_text(encoding="utf-8"))
        check(meta["name"] == name == agent["interface"]["display_name"], f"{name}: inconsistent name")
        desc = meta["description"].strip()
        check(desc.startswith("Use when ") and len(desc) <= 250, f"{name}: trigger description")
        lengths[name] = len(desc)
        implicit = agent.get("policy", {}).get("allow_implicit_invocation", True)
        check(implicit is (tags[name] == ""), f"{name}: policy and chart differ")
        if name in LEGACY:
            dest = SKILLS_DIR / LEGACY[name]
            owner = SKILLS_DIR / Path(LEGACY[name]).parts[0]
            check(dest.is_file() and f"`{owner.name}`" in text, f"{name}: missing destination")
            check(f"({dest.relative_to(owner).as_posix()})" in (owner / "SKILL.md").read_text(),
                  f"{owner}: missing mode link")
        check_package_links(directory)

    canonical = (ROOT / "references/strategies.md").read_text()
    local = (SKILLS_DIR / "prompt-polish/references/strategies.md").read_text()
    check(local == canonical.replace("../skills/prompt-polish/SKILL.md", "../SKILL.md"),
          "Refresh the portable prompt-polish reference and its return link")
    lookup = "prompt-regression-commit.sh"
    check((SKILLS_DIR / "find-a-bug/scripts" / lookup).read_bytes() ==
          (SKILLS_DIR / "superpowers-systematic-debugging" / lookup).read_bytes(),
          "Regression lookup scripts differ")
    eligible = [lengths[n] for n, tag in tags.items() if not tag]
    print(f"polish {versions.pop()} | {len(lengths)} entries | {len(eligible)} implicit | "
          f"{len(ON_DEMAND)} on demand | {len(LEGACY)} legacy")
    print(f"Description characters: {sum(lengths.values())} total, "
          f"{sum(eligible)} implicit, {max(lengths.values())} longest")


if __name__ == "__main__":
    main()
