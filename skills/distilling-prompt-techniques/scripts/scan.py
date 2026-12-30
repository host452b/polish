"""Index local skill text or check short excerpts against the source files."""

import argparse
import json
import os
import re
import sys
from itertools import islice
from pathlib import Path

TEXT = {".md", ".mdx", ".txt", ".rst", ".prompt", ".yaml", ".yml", ".jinja", ".jinja2", ".j2"}
OMIT = {".git", ".venv", "node_modules", "__pycache__"}


def inventory(root):
    """Assign each resource to its nearest skill directory."""
    if root.is_symlink() or not root.is_dir():
        raise ValueError("Supply a local directory without a symbolic link.")
    files, skipped, skills = {}, [], set()

    def on_error(error):
        raise error

    for current, dirs, names in os.walk(root, onerror=on_error):
        folder = Path(current)
        for name in sorted(dirs):
            path = folder / name
            if name in OMIT or path.is_symlink():
                skipped.append(path.relative_to(root).as_posix())
                dirs.remove(name)
        dirs.sort()
        parent = next((p for p in folder.parents if p in skills), None)
        entry = folder / "SKILL.md"
        if "SKILL.md" in names and not entry.is_symlink() and entry.is_file():
            skills.add(folder)
            parent = folder
        for name in sorted(names):
            path = folder / name
            if path.suffix.lower() not in TEXT:
                continue
            relative = path.relative_to(root).as_posix()
            if path.is_symlink() or not path.is_file():
                skipped.append(relative)
                continue
            owner = parent.relative_to(root).as_posix() if parent else None
            files[relative] = owner
    if not files:
        raise ValueError("No supported text files found.")
    return files, skipped, sorted(p.relative_to(root).as_posix() for p in skills)


def scan(root, files, skipped, skills, terms, limit):
    query = re.compile("|".join(map(re.escape, terms)), re.IGNORECASE) if terms else None
    matches = []
    count = 0
    for name, owner in files.items():
        if not terms:
            continue
        try:
            with (root / name).open(encoding="utf-8") as stream:
                for number, line in enumerate(stream, 1):
                    hit = query.search(line)
                    if not hit:
                        continue
                    count += 1
                    if len(matches) < limit:
                        start = max(0, hit.end() - 400, hit.start() - 120)
                        preview = line[start:start + 400].rstrip()
                        matches.append(dict(skill=owner, path=name, line=number, text=preview))
        except UnicodeDecodeError:
            skipped.append(name)
    return dict(skills=skills, files=files, skipped=skipped, matches=matches, match_count=count)


def verify(root, files, skills, records, require_all, targets):
    if not isinstance(records, list) or not records:
        raise ValueError("Supply a nonempty JSON array of excerpts.")
    covered, cited = set(), set()
    for index, item in enumerate(records, 1):
        if not isinstance(item, dict):
            raise ValueError(f"Invalid record {index}.")
        name, line, quote = (item.get(field) for field in ("path", "line", "quote"))
        if not isinstance(name, str) or name not in files:
            raise ValueError(f"Unknown source in record {index}.")
        if type(line) is not int or line < 1 or not isinstance(quote, str) or not quote.strip():
            raise ValueError(f"Invalid line or quote in record {index}.")
        quote = quote.replace("\r\n", "\n").strip("\n")
        with (root / name).open(encoding="utf-8") as stream:
            actual = "".join(islice(stream, line - 1, line + quote.count("\n")))
        if quote not in actual:
            raise ValueError(f"Quote mismatch at {name}:{line}.")
        owner = files[name]
        if "skill" in item and item["skill"] != owner:
            raise ValueError(f"Wrong skill in record {index}.")
        cited.add(name)
        if owner is not None:
            covered.add(owner)
    missing = sorted(set(skills) - covered)
    if require_all and (missing or not skills):
        raise ValueError(f"Check skill coverage. Missing entries: {missing or 'no skill roots'}.")
    result = dict(verified=len(records), covered=len(covered), missing=missing)
    if targets is not None:
        requested = json.loads(targets.read_text(encoding="utf-8"))
        if (not isinstance(requested, list) or not requested
                or not all(isinstance(item, str) for item in requested)
                or len(set(requested)) != len(requested)):
            raise ValueError("Supply a nonempty JSON array of unique target paths.")
        absent = sorted(set(requested) - covered - cited)
        if absent:
            raise ValueError(f"Missing excerpts for requested paths: {absent}.")
        result["targets_verified"] = len(requested)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--find", action="append", default=[], metavar="TEXT")
    mode.add_argument("--verify", type=Path, metavar="JSON")
    parser.add_argument("--limit", type=int, default=40)
    coverage = parser.add_mutually_exclusive_group()
    coverage.add_argument("--all-skills", action="store_true", help="Require excerpts for all skill roots, including nested ones.")
    coverage.add_argument("--targets", type=Path, metavar="JSON", help="Require excerpts for listed skill directories or exact files.")
    args = parser.parse_args()
    if args.limit < 1 or any(not term.strip() for term in args.find):
        parser.error("Use a positive limit and nonempty search terms.")
    if (args.all_skills or args.targets) and not args.verify:
        parser.error("Use --all-skills or --targets only with --verify.")
    try:
        files, skipped, skills = inventory(args.root)
        if args.verify:
            records = json.loads(args.verify.read_text(encoding="utf-8"))
            result = verify(args.root, files, skills, records, args.all_skills, args.targets)
        else:
            result = scan(args.root, files, skipped, skills, args.find, args.limit)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    json.dump(result, sys.stdout, ensure_ascii=False)
    print()


if __name__ == "__main__":
    main()
