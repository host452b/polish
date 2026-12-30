"""Run with python3 -B scripts/test_skill_routing.py."""

import unittest
from xml.etree import ElementTree

import generate_skill_routing_sankey as routing


class RoutingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = routing.load_catalog()
        cls.counts = {r["name"]: 0 for r in cls.rows}

    def test_automatic_discovery(self):
        for row in self.rows:
            with self.subTest(skill=row["name"]):
                self.assertFalse(row["manual"])
                self.assertNotIn(row["name"], row["example"])
                self.assertNotEqual(row["other"], row["name"])

    def test_demo_totals_and_legacy_names(self):
        self.assertTrue(routing.LEGACY.keys().isdisjoint(self.counts))
        for group in routing.allocate(self.rows).values():
            self.assertEqual(sum(r["count"] for r in group), 100)
            self.assertAlmostEqual(sum(r["pct"] for r in group), 100)

    def test_conditional_denominator_and_empty_domains(self):
        counts = dict(self.counts, **{"find-a-bug": 2, "before-git-push": 3, "prompt-polish": 9})
        groups = routing.allocate(self.rows, counts)
        shares = {r["name"]: r["pct"] for group in groups.values() for r in group}
        self.assertEqual(shares["find-a-bug"], 40)
        self.assertEqual(shares["prompt-polish"], 100)
        self.assertEqual(shares["git-commit-message"], 0)
        self.assertIsNone(shares["english-course-director"])
        self.assertEqual(routing.label(None), "—")
        self.assertEqual(routing.label(0), "0%")

    def test_invalid_imports(self):
        for value in (-1, 1.2, True, "2", 1000000):
            with self.subTest(value=value), self.assertRaises(ValueError):
                routing.allocate(self.rows, dict(self.counts, **{"find-a-bug": value}))
        for counts in ({}, dict(self.counts, unknown=1)):
            with self.assertRaises(ValueError):
                routing.allocate(self.rows, counts)

    def test_band_edges(self):
        for i, (minimum, color, _) in enumerate(routing.BANDS):
            if i:
                self.assertEqual(routing.color(minimum), color)
                self.assertEqual(routing.color(minimum - 0.01), routing.BANDS[i - 1][1])
        self.assertEqual(routing.color(0), routing.color(None))

    def test_flow_widths(self):
        for counts in (None, self.counts, dict(self.counts, **{"find-a-bug": 999999})):
            for group in routing.allocate(self.rows, counts).values():
                chart = ElementTree.fromstring("<g>" + routing.chart(group) + "</g>")
                widths = []
                for scope in chart.findall("g"):
                    paths = scope.findall("g/path")
                    width = sum(float(p.attrib["stroke-width"]) for p in paths)
                    for bar in scope.findall("rect"):
                        self.assertAlmostEqual(width, float(bar.attrib["height"]))
                    widths.append(width)
                self.assertAlmostEqual(sum(widths), float(chart.find("rect").attrib["height"]))


if __name__ == "__main__":
    unittest.main()
