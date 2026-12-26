"""Negative controls for finite input/effect distinctions."""
import json
from pathlib import Path
import unittest

from handshake import collision
from negative import dispatch_worlds, minimal_fields, report


ROOT = Path(__file__).resolve().parent


class MinimalFieldTests(unittest.TestCase):
    def test_minimal_subset_and_supplied_lawful_variant(self):
        rows = [
            {"world": "lawful-a", "ticket": "T", "balance": 20, "mode": 1,
             "effect": {"pixels": 100}},
            {"world": "lawful-b", "ticket": "T", "balance": 20, "mode": 0,
             "effect": {"pixels": 50}},
            {"world": "fault", "ticket": "T", "balance": 19, "mode": 1,
             "effect": {"pixels": 90}},
        ]
        chosen = minimal_fields(rows, ["ticket", "balance", "mode"])
        self.assertEqual(chosen, ["balance", "mode"])
        projected = [{"world": r["world"],
                      "input": {k: r[k] for k in chosen},
                      "effect": r["effect"]} for r in rows]
        self.assertIsNone(collision(projected))

    def test_dispatch_pixel_counterexamples_keep_required_distinctions(self):
        source = json.loads((ROOT / "distinctions.json").read_text(encoding="utf-8-sig"))
        all_controls = json.loads((ROOT / "controls.json").read_text(encoding="utf-8-sig"))
        controls = next(x for x in all_controls if x["slug"] == "cascade10-dispatch")
        rows, fields = dispatch_worlds(source, controls)
        self.assertEqual(len(rows), 2 * source["collisions"] + len(controls["root"]["tests"]))
        self.assertEqual(len(source["counterexamples"]), source["collisions"])
        result = report(rows, fields, "dispatch pixels")
        self.assertIn("stock", result["minimal_fields"])
        self.assertIn("next_shipment", result["minimal_fields"])
        self.assertIn("mode", result["minimal_fields"])
        self.assertIsNone(result["collision"])
        projected = [{"world": r["world"],
                      "input": {k: r[k] for k in result["minimal_fields"]},
                      "effect": r["effect"]} for r in rows]
        self.assertIsNone(collision(projected))

    def test_excludes_answer_and_identity(self):
        for k in ("world","effect"):
            with self.assertRaises(ValueError):minimal_fields([dict(world="a",effect=0)], [k])

    def test_telemetry_missing_is_distinct_from_measured_zero(self):
        rows = [
            {"world": "missing", "count": None, "present": False,
             "effect": {"measurement": "missing"}},
            {"world": "measured-zero", "count": 0, "present": True,
             "effect": {"measurement": "zero"}},
            {"world": "measured-one", "count": 1, "present": True,
             "effect": {"measurement": "positive"}},
        ]
        chosen = minimal_fields(rows, ["count", "present"])
        self.assertEqual(chosen, ["count"])
        projected = [{"world": r["world"], "input": {k: r[k] for k in chosen},
                      "effect": r["effect"]} for r in rows]
        self.assertIsNone(collision(projected))
        self.assertNotEqual(rows[0]["count"], rows[1]["count"])

    def test_returned_and_consumed_are_different_effects(self):
        rows = [
            {"world": "returned-only", "ticket": "R", "outcome": "returned",
             "consumed": False, "effect": {"recipient": "not-observed"}},
            {"world": "recipient-consumed", "ticket": "R", "outcome": "consumed",
             "consumed": True, "effect": {"recipient": "read"}},
            {"world": "lawful-consumed-variant", "ticket": "R", "outcome": "consumed",
             "consumed": True, "effect": {"recipient": "read"}},
        ]
        chosen = minimal_fields(rows, ["ticket", "outcome", "consumed"])
        self.assertEqual(chosen, ["outcome"])
        projected = [{"world": r["world"], "input": {k: r[k] for k in chosen},
                      "effect": r["effect"]} for r in rows]
        self.assertIsNone(collision(projected))

    def test_same_input_with_different_effect_is_not_separable(self):
        rows = [
            {"world": "a", "key": "same", "effect": "red"},
            {"world": "b", "key": "same", "effect": "blue"},
        ]
        self.assertIsNotNone(collision([
            {"world": r["world"], "input": {"key": r["key"]}, "effect": r["effect"]}
            for r in rows
        ]))
        with self.assertRaises(ValueError):
            # No supplied candidate field can distinguish this pair.
            minimal_fields(rows, [])


if __name__ == "__main__":
    unittest.main()
