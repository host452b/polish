"""Exercise both standalone helpers without installing the plugin."""

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SKILLS = Path(__file__).resolve().parents[1] / "skills"
SCAN = SKILLS / "distilling-prompt-techniques/scripts/scan.py"
PAIR = SKILLS / "evaluating-deliverables/scripts/blind_pair.py"


class HelperTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.corpus = self.root / "samples"
        for name in ["a", "b", "a/nested"]:
            path = self.corpus / name
            path.mkdir(parents=True)
            (path / "SKILL.md").write_text("Keep the original.\n", encoding="utf-8")
        (self.corpus / "a/reviewer.md").write_text(
            "Review\nCheck the good case.\nThen check the faulty case.\n", encoding="utf-8"
        )

    def invoke(self, script, *args, ok=True):
        result = subprocess.run(
            [sys.executable, str(script), *map(str, args)],
            cwd=self.root, capture_output=True, text=True
        )
        self.assertEqual(result.returncode, 0 if ok else 2, result.stderr)
        return result.stdout

    def verify(self, records, *options, ok=True):
        ledger = self.root / "ledger.json"
        ledger.write_text(json.dumps(records), encoding="utf-8")
        return self.invoke(SCAN, self.corpus, "--verify", ledger, *options, ok=ok)

    def test_inventory_and_search(self):
        result = json.loads(self.invoke(SCAN, self.corpus, "--find", "CHECK", "--limit", 1))
        self.assertEqual(result["skills"], ["a", "a/nested", "b"])
        self.assertEqual(result["files"]["a/nested/SKILL.md"], "a/nested")
        self.assertEqual(result["match_count"], 2)
        self.assertEqual(len(result["matches"]), 1)
        self.assertEqual(result["matches"][0]["path"], "a/reviewer.md")

    def test_multiline_and_coverage(self):
        first = dict(skill="a", path="a/reviewer.md", line=2, quote="good case.\nThen check")
        second = dict(skill="b", path="b/SKILL.md", line=1, quote="original")
        self.verify([first, first], "--all-skills", ok=False)
        nested = dict(path="a/nested/SKILL.md", line=1, quote="original")
        self.verify([first, second], "--all-skills", ok=False)
        result = json.loads(self.verify([first, second, nested], "--all-skills"))
        self.assertEqual(result, dict(covered=3, verified=3, missing=[]))
        for change in [dict(line=1), dict(quote="good case.\nThen skip"), dict(skill="b")]:
            self.verify([{**first, **change}], ok=False)

    def test_nested_skill_cannot_cover_parent(self):
        entry = dict(path="a/nested/SKILL.md", line=1, quote="original")
        other = dict(path="b/SKILL.md", line=1, quote="original")
        self.verify([entry, other], "--all-skills", ok=False)
        self.verify([{**entry, "skill": "a"}], ok=False)

    def test_explicit_targets_include_templates(self):
        targets = self.root / "targets.json"
        targets.write_text(json.dumps(["a", "a/reviewer.md"]))
        skill = dict(path="a/SKILL.md", line=1, quote="original")
        template = dict(path="a/reviewer.md", line=2, quote="good case")
        self.verify([skill, skill], "--targets", targets, ok=False)
        result = json.loads(self.verify([skill, template], "--targets", targets))
        self.assertEqual(result["targets_verified"], 2)
        self.assertEqual(result["missing"], ["a/nested", "b"])
        targets.write_text(json.dumps(["a/SKILL.md", "a/reviewer.md"]))
        self.verify([template], "--targets", targets, ok=False)
        self.verify([skill, template], "--targets", targets)
        for invalid in [[], ["unknown"], ["a", "a"], ["a", 2]]:
            targets.write_text(json.dumps(invalid))
            self.verify([skill], "--targets", targets, ok=False)

    def test_long_template_line_and_skipped_directory(self):
        (self.corpus / "b/template.jinja2").write_text("答" * 501 + "Check this.")
        (self.corpus / "b/shared").symlink_to(self.corpus / "a")
        result = json.loads(self.invoke(SCAN, self.corpus, "--find", "check this"))
        self.assertIn("b/shared", result["skipped"])
        self.assertIn("Check this", result["matches"][0]["text"])
        self.assertLessEqual(len(result["matches"][0]["text"]), 400)

    def test_reject_foreign_paths(self):
        outside = self.root / "private.md"
        outside.write_text("private")
        (self.corpus / "a/link.md").symlink_to(outside)
        for path in ["../private.md", "a/link.md", str(outside)]:
            self.verify([dict(path=path, line=1, quote="private")], ok=False)

    def test_pair_keeps_mapping_outside_review(self):
        sources = [self.corpus / "a/reviewer.md", self.corpus / "b/SKILL.md"]
        before = {str(p.resolve()): p.read_bytes() for p in sources}
        stage = Path(self.invoke(PAIR, *sources).strip())
        self.addCleanup(shutil.rmtree, stage)
        key = json.loads((stage / "key.json").read_text())
        self.assertEqual(set(key.values()), set(before))
        self.assertEqual(set(key), {"A.md", "B.md"})
        self.assertEqual({p.name for p in (stage / "review").iterdir()}, set(key))
        for label, source in key.items():
            self.assertEqual((stage / "review" / label).read_bytes(), before[source])
            self.assertEqual(Path(source).read_bytes(), before[source])

    def test_pair_rejects_same_file_or_different_types(self):
        source = self.corpus / "a/reviewer.md"
        other = self.root / "draft.txt"
        other.write_text("draft")
        self.invoke(PAIR, source, source, ok=False)
        self.invoke(PAIR, source, other, ok=False)


if __name__ == "__main__":
    unittest.main()
