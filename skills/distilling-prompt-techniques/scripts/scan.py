"""Index local skill text or check short excerpts against the source files."""

import argparse
import json
import os
import sys
from itertools import islice
from pathlib import Path

TEXT = {".md", ".mdx", ".txt", ".rst", ".prompt", ".yaml", ".yml", ".jinja", ".j2"}
OMIT = {".git", ".venv", "node_modules", "__pycache__"}


def inventory(root):
    """Assign nested resources to the outermost skill in the requested tree."""
    if root.is_symlink() or not root.is_dir():
        raise ValueError("Supply a local directory without a symbolic link.")
    files, skipped, skills = {}, [], set()

    def on_error(error):
        raise error

    for current, dirs, names in os.walk(root, onerror=on_error):
        folder = Path(current)
        dirs[:] = sorted(d for d in dirs if d not in OMIT and not (folder / d).is_symlink())
        parent = next((p for p in folder.parents if p in skills), None)
        if parent is None and "SKILL.md" in names and not (folder / "SKILL.md").is_symlink():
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
    matches = []
    count = 0
    for name, owner in files.items():
        if not terms:
            continue
        try:
            with (root / name).open(encoding="utf-8") as stream:
                for number, line in enumerate(stream, 1):
                    lower = line.casefold()
                    if not any(term in lower for term in terms):
                        continue
                    count += 1
                    if len(matches) < limit:
                        matches.append(dict(skill=owner, path=name, line=number, text=line.strip()[:400]))
        except UnicodeDecodeError:
            skipped.append(name)
    return dict(skills=skills, files=files, skipped=skipped, matches=matches, match_count=count)


def verify(root, files, skills, records, require_all):
    if not isinstance(records, list) or not records:
        raise ValueError("Supply a nonempty JSON array of excerpts.")
    covered = set()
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
        if owner is not None:
            covered.add(owner)
    missing = sorted(set(skills) - covered)
    if require_all and (missing or not skills):
        raise ValueError(f"Check skill coverage. Missing entries: {missing or 'no skill roots'}.")
    return dict(verified=len(records), covered=len(covered), missing=missing)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--find", action="append", default=[], metavar="TEXT")
    mode.add_argument("--verify", type=Path, metavar="JSON")
    parser.add_argument("--limit", type=int, default=40)
    parser.add_argument("--all-skills", action="store_true")
    args = parser.parse_args()
    if args.limit < 1 or (args.all_skills and not args.verify):
        parser.error("Use a positive limit. Use --all-skills only with --verify.")
    try:
        files, skipped, skills = inventory(args.root)
        if args.verify:
            records = json.loads(args.verify.read_text(encoding="utf-8"))
            result = verify(args.root, files, skills, records, args.all_skills)
        else:
            result = scan(args.root, files, skipped, skills, [s.casefold() for s in args.find], args.limit)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    json.dump(result, sys.stdout, ensure_ascii=False)
    print()


if __name__ == "__main__":
    main()
