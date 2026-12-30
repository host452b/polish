"""Stage two standalone files for a reviewer who cannot see the private key."""

import argparse
import json
import secrets
import shutil
import tempfile
from pathlib import Path


def stage(first, second):
    paths = [first, second]
    if any(p.is_symlink() or not p.is_file() for p in paths):
        raise ValueError("Supply two regular files without symbolic links.")
    if first.samefile(second):
        raise ValueError("Supply two different files.")
    suffix = first.suffix.lower()
    if not suffix or suffix != second.suffix.lower():
        raise ValueError("Use the same file extension for both drafts.")

    secrets.SystemRandom().shuffle(paths)
    root = Path(tempfile.mkdtemp(prefix="blind-review-"))
    try:
        review = root / "review"
        review.mkdir()
        key = {}
        for label, source in zip("AB", paths):
            name = label + suffix
            shutil.copyfile(source, review / name)
            key[name] = str(source.resolve())
        (root / "key.json").write_text(json.dumps(key, indent=2), encoding="utf-8")
    except BaseException:
        shutil.rmtree(root)
        raise
    return root


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("first", type=Path)
    parser.add_argument("second", type=Path)
    args = parser.parse_args()
    try:
        print(stage(args.first, args.second))
    except (OSError, ValueError) as error:
        parser.error(str(error))
