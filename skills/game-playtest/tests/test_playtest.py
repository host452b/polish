import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/playtest.py"
GODOT = os.getenv("GODOT_BIN")


class PlaytestTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.work = Path(tmp.name).resolve()

    def cli(self, *args, ok=True):
        result = subprocess.run([sys.executable, "-B", str(SCRIPT), *map(str, args)],
                                text=True, capture_output=True, timeout=40)
        self.assertEqual(result.returncode, 0 if ok else 1, result.stderr + result.stdout)
        return json.loads(result.stdout) if ok else result.stderr

    def bundle(self, name, energy=23, scenario="break"):
        folder = self.work / name / "capture-0001"
        folder.mkdir(parents=True)
        data = {"run_id": name, "status": "runtime_confirmed", "scenario": scenario}
        (folder.parent / "build-info.json").write_text(json.dumps(data))
        (folder.parent / "runtime.json").write_text(json.dumps({"run_id": name}))
        snap = {"run_id": name, "scene": "office", "ms": 80, "screen": "headless",
                "state_supplied": True, "state": {"energy": energy}}
        (folder / "snapshot.json").write_text(json.dumps(snap))
        (folder / "events.jsonl").write_text('{"event":"rest","ms":42}\n')
        (folder / "feedback.md").write_text("## Player note\n\nCan I rest again?")
        return folder

    def test_no_observation_no_score(self):
        result = self.cli("evaluate", self.bundle("one"))
        self.assertIsNone(result["fun_score"])
        self.assertEqual(result["loop"], "unverified")
        self.assertEqual(result["replay_intent"], "unverified")
        self.assertEqual(result["player_note"], "Can I rest again?")

    def test_reject_mixed_runs_and_future_events(self):
        folder = self.bundle("one")
        (folder / "events.jsonl").write_text('{"event":"late","ms":91}\n')
        self.assertIn("event", self.cli("capture", folder, ok=False))
        (folder.parent / "runtime.json").write_text('{"run_id":"two"}')
        self.assertIn("different sessions", self.cli("capture", folder, ok=False))

    def test_missing_screenshot(self):
        folder = self.bundle("one")
        snap = folder / "snapshot.json"
        snap.write_text(snap.read_text().replace("headless", "saved"))
        self.assertIn("screenshot.png", self.cli("capture", folder, ok=False))

    def test_compare_only_matching_checkpoints(self):
        left, right = self.bundle("one"), self.bundle("two", 43)
        result = self.cli("compare", left, right)
        self.assertEqual(result["state_changes"]["energy"], {"before": 23, "after": 43})
        self.cli("compare", left, left, ok=False)
        self.cli("compare", left, self.bundle("three", scenario="new"), ok=False)
        meta = right.parent / "build-info.json"
        meta.write_text(meta.read_text().replace("runtime_confirmed", "unverified"))
        self.cli("compare", left, right, ok=False)

    def test_wrong_digest_prevents_launch(self):
        out = self.work / "wrong"
        err = self.cli("verify", "--executable", sys.executable, "--sha256", "0"*64,
                       "--out", out, "--scenario", "test", ok=False)
        self.assertIn("SHA-256", err)
        self.assertFalse(out.exists())

    @unittest.skipUnless(shutil.which("true"), "Requires the true utility.")
    def test_no_adapter_is_not_a_pass(self):
        out = self.work / "absent"
        command = ["verify", "--executable", shutil.which("true"), "--out", out, "--scenario", "test"]
        self.cli(*command, ok=False)
        manifest = out / "build-info.json"
        old = manifest.read_text()
        self.assertEqual(json.loads(old)["exit_code"], 0)
        self.assertEqual(json.loads(old)["status"], "unverified")
        self.cli(*command, ok=False)
        self.assertEqual(old, manifest.read_text())

    @unittest.skipUnless(GODOT, "Set GODOT_BIN to test Godot 4.")
    def test_project_and_pack(self):
        project = self.work / "game"
        shutil.copytree(ROOT / "tests/fixture", project)
        shutil.copy(ROOT / "adapters/godot/playtest.gd", project)
        pack = self.work / "sample.pck"
        subprocess.run([GODOT, "--path", project, "--headless", "--script", "pack.gd", "--", pack],
                       timeout=15, check=True)
        sha = hashlib.sha256(pack.read_bytes()).hexdigest()
        shared = ["verify", "--godot", GODOT, "--scenario", "break", "--timeout", "20"]
        for kind, target in [("project", project), ("pack", pack)]:
            out = self.work / kind
            flags = ["--sha256", sha] if kind == "pack" else []
            evidence = self.cli(*shared, "--"+kind, target, "--out", out, "--headless",
                                "--revision", "fixture-a", *flags)
            self.assertEqual(evidence["status"], "runtime_confirmed")
            bundle = self.cli("capture", out / "capture-0001")
            self.assertEqual(bundle["snapshot"]["state"]["energy"], 43)
            self.assertEqual(bundle["snapshot"]["screen"], "headless")
            self.assertEqual(len(bundle["events"]), 32)
            self.assertEqual(bundle["events"][-1]["event"], "loop_complete")
        self.cli(*shared, "--pack", pack, "--out", self.work / "bad", "--headless",
                 "--revision", "fixture-b", ok=False)

        report = self.cli("compare", self.work / "project/capture-0001", self.work / "pack/capture-0001")
        self.assertEqual(report["state_changes"], {})
        self.assertEqual(report["after"]["loop"], "reported")
        # Change the checkout while the previous package stays fixed.
        source = project / "main.gd"
        source.write_text(source.read_text().replace("energy += 20", "energy += 0"))
        changed = self.work / "changed"
        self.cli(*shared, "--project", project, "--out", changed, "--headless")
        report = self.cli("compare", self.work / "pack/capture-0001", changed / "capture-0001")
        self.assertEqual(report["state_changes"]["energy"], {"before": 43, "after": 23})
        if os.getenv("PLAYTEST_WINDOWED") == "1":
            out = self.work / "windowed"
            self.cli(*shared, "--project", project, "--out", out)
            shot = out / "capture-0001"
            self.assertEqual(self.cli("capture", shot)["snapshot"]["screen"], "saved")
            self.assertEqual(self.cli("evaluate", shot)["player_note"], "The energy meter changed.")


if __name__ == "__main__":
    unittest.main()
