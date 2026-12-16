#!/usr/bin/env python3
"""Run a local Godot playtest and report only the evidence it produced."""

import argparse
import hashlib
import json
import secrets
import shutil
import subprocess
import sys
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    value = json.loads(path.read_text(encoding="utf-8"))
    require(isinstance(value, dict), f"Expected a JSON object in {path.name}")
    return value


def digest(path):
    result = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            result.update(block)
    return result.hexdigest()


def checkout(project):
    def git(*args):
        return subprocess.check_output(["git", "-C", str(project), *args],
                                       stderr=subprocess.DEVNULL, text=True).strip()
    try:
        git("ls-files", "--error-unmatch", "project.godot")
        return {"head": git("rev-parse", "HEAD"), "dirty": bool(git("status", "--porcelain"))}
    except (OSError, subprocess.CalledProcessError):
        return None


def verify(args):
    """Bind the exact launch target to a fresh response from the running game."""
    folder = args.out.resolve()
    binary = shutil.which(str(args.executable or args.godot))
    require(binary, "Cannot locate the executable. Supply its full path.")
    exe = Path(binary).resolve(strict=True)
    command = [str(exe)]
    sources = {"executable": exe}
    project = None
    if args.project:
        project = args.project.resolve(strict=True)
        require((project / "project.godot").is_file(), "Expected a Godot project directory.")
        require(not folder.is_relative_to(project), "Keep playtest output outside the project.")
        require(not args.sha256, "A project checkout has no package digest. Use --pack.")
        command += ["--path", str(project)]
        kind = "project"
    elif args.pack:
        sources["pack"] = args.pack.resolve(strict=True)
        command += ["--main-pack", str(sources["pack"])]
        kind = "pack"
    else:
        kind = "executable"
        require(args.godot is None, "Choose --godot or --executable.")
        sidecar = exe.with_suffix(".pck")
        if sidecar.is_file():
            sources["sidecar"] = sidecar
    if args.headless:
        command.append("--headless")
    hashes = {key: digest(path) for key, path in sources.items()}
    if args.sha256:
        key = "pack" if args.pack else "executable"
        require(hashes[key] == args.sha256.lower(), f"Wrong {key} SHA-256. Launch cancelled.")
    info = {"run_id": secrets.token_hex(16), "scenario": args.scenario, "kind": kind,
            "hashes": hashes, "pinned": bool(args.sha256), "target": str(exe),
            "checkout": checkout(project) if project else None, "status": "unverified"}
    folder.mkdir(mode=0o700, parents=True, exist_ok=False)
    command += ["--", f"--playtest-dir={folder}", f"--playtest-id={info['run_id']}"]
    manifest = folder / "build-info.json"

    def save():
        manifest.write_text(json.dumps(info, indent=2) + "\n", encoding="utf-8")

    save()
    try:
        process = subprocess.run(command, check=False, timeout=args.timeout, stdout=sys.stderr,
                                 cwd=project or sources.get("pack", exe).parent)
        info["exit_code"] = process.returncode
        require(info["exit_code"] == 0, "The game exited with an error.")
        runtime = read(folder / "runtime.json")
        require(runtime.get("run_id") == info["run_id"], "Wrong runtime session.")
        require(runtime.get("executable") and Path(runtime["executable"]).resolve() == exe,
                "The game reported another executable.")
        require(runtime.get("engine"), "Missing runtime engine version.")
        if args.revision:
            require(runtime.get("revision") == args.revision, "Wrong or missing embedded revision.")
        require(all(digest(path) == hashes[k] for k, path in sources.items()),
                "A launch artifact changed during the run.")
        info["status"] = "runtime_confirmed"
        info["engine"] = runtime["engine"]
        info["revision"] = runtime.get("revision", "")
    finally:
        save()
    return info


def capture(folder):
    """Read a single F2 bundle without launching any executable."""
    folder = folder.resolve(strict=True)
    info = read(folder.parent / "build-info.json")
    runtime = read(folder.parent / "runtime.json")
    shot = read(folder / "snapshot.json")
    require(info.get("run_id") and info["run_id"] == runtime.get("run_id") == shot.get("run_id"),
            "Capture and runtime belong to different sessions.")
    require(isinstance(shot.get("state"), dict) and type(shot.get("state_supplied")) is bool
            and isinstance(shot.get("scene"), str) and type(shot.get("ms")) is int
            and shot["ms"] >= 0, "Invalid snapshot. Check scene, state and time.")
    events = [json.loads(line) for line in (folder / "events.jsonl").read_text(
        encoding="utf-8").splitlines() if line.strip()]
    last = 0
    for event in events:
        require(isinstance(event, dict) and isinstance(event.get("event"), str)
                and type(event.get("ms")) is int and last <= event["ms"] <= shot["ms"],
                "Invalid event or time outside the snapshot.")
        last = event["ms"]
    screen = shot.get("screen")
    require(screen in ("saved", "headless", "unavailable"), "Unknown screenshot status.")
    if screen == "saved":
        with (folder / "screenshot.png").open("rb") as image:
            require(image.read(8) == b"\x89PNG\r\n\x1a\n", "Invalid PNG signature.")
    return {"build": info, "snapshot": shot, "events": events,
            "ticket": (folder / "feedback.md").read_text(encoding="utf-8")}


def evaluate(bundle):
    """Produce a review worksheet. Human judgments require a separate observation."""
    shot, build = bundle["snapshot"], bundle["build"]
    events = [e["event"] for e in bundle["events"]]
    return {
        "scenario": build["scenario"], "runtime": build["status"],
        "scene": shot["scene"], "screen": shot["screen"], "event_trace": events,
        "state_supplied": shot["state_supplied"],
        "loop": "reported" if "loop_complete" in events else "unverified",
        "restart": "reported" if "restart" in events else "unverified",
        "understanding": "unverified", "replay_intent": "unverified", "fun_score": None,
        "player_note": bundle["ticket"].partition("## Player note\n")[2].strip(),
    }


def compare(left, right):
    a, b = left["build"], right["build"]
    require(a["scenario"] == b["scenario"], "Use captures from the same scenario.")
    require(a["run_id"] != b["run_id"], "Choose two distinct playtest sessions.")
    require(a["status"] == b["status"] == "runtime_confirmed", "Unverified runtime.")
    before, after = left["snapshot"], right["snapshot"]
    changes = {}
    if before["state_supplied"] and after["state_supplied"] and before["scene"] == after["scene"]:
        for key in sorted(before["state"].keys() | after["state"].keys()):
            pair = [s["state"][key] for s in (before, after) if key in s["state"]]
            if len(pair) != 2 or pair[0] != pair[1] or type(pair[0]) != type(pair[1]):
                changes[key] = {k: s["state"][key] for k, s in [("before", before), ("after", after)]
                                if key in s["state"]}
    else:
        changes = None
    return {"targets": [a, b], "before": evaluate(left), "after": evaluate(right),
            "state_changes": changes}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    modes = cli.add_subparsers(dest="mode", required=True)
    run = modes.add_parser("verify", help="Launch a trusted Godot build with the playtest adapter.")
    targets = run.add_mutually_exclusive_group(required=True)
    targets.add_argument("--project", type=Path)
    targets.add_argument("--pack", type=Path)
    targets.add_argument("--executable", help="Path to a native game binary.")
    run.add_argument("--godot", help="Godot runner for a project or PCK.")
    run.add_argument("--sha256", help="Expected PCK or native binary digest.")
    run.add_argument("--revision", help="Expected playtest/revision project setting.")
    run.add_argument("--out", required=True, type=Path, help="New private output directory.")
    run.add_argument("--scenario", required=True, help="Stable name for a route and checkpoint.")
    run.add_argument("--headless", action="store_true")
    run.add_argument("--timeout", type=float, help="Maximum runtime in seconds.")
    for mode in ("capture", "evaluate", "compare"):
        cmd = modes.add_parser(mode)
        cmd.add_argument("folder", type=Path)
        if mode == "compare":
            cmd.add_argument("second", type=Path)
    args = cli.parse_args()
    try:
        if args.mode == "verify":
            require(args.executable or args.godot, "Supply --godot for a project or PCK.")
            require(args.scenario.strip(), "Supply a scenario name.")
            result = verify(args)
        else:
            result = capture(args.folder)
            if args.mode == "evaluate":
                result = evaluate(result)
            elif args.mode == "compare":
                result = compare(result, capture(args.second))
        print(json.dumps(result, indent=2, ensure_ascii=False))
    except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired) as error:
        cli.exit(1, f"Playtest unverified. {error}\n")


if __name__ == "__main__":
    main()
