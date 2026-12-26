"""Focused contract tests for the local candidate runner."""
import shutil
import unittest
import uuid
from pathlib import Path

from localrun import run


class LocalRunTests(unittest.TestCase):
    slug = "cascade01-duplex"

    def setUp(self):
        self.work = Path(__file__).resolve().parent / (".test-work-" + uuid.uuid4().hex)
        self.work.mkdir()

    def tearDown(self):
        if self.work.exists():
            shutil.rmtree(self.work)

    def test_clean_and_lawful_controls_pass(self):
        for world in ("clean", "lawful"):
            with self.subTest(world=world):
                result = run(self.slug, world, self.work)
                self.assertEqual(result["outcome"], "pass", result)
                self.assertEqual(result["failed_checks"], 0)

    def test_each_mutation_is_detected(self):
        for world in ("A", "B", "AB"):
            with self.subTest(world=world):
                result = run(self.slug, world, self.work)
                self.assertEqual(result["outcome"], "pass", result)
                self.assertTrue(any(x.startswith("target/") for x in result["red_ids"]), result)

    def test_wired_probe_is_distinguished_without_leaf_edits(self):
        result = run(self.slug, "W", self.work)
        self.assertEqual(result["outcome"], "pass", result)
        self.assertTrue(result["evidence"]["wired_probe"]["distinguished"])
        self.assertTrue(result["evidence"]["source_unchanged"])

    def test_restore_runs_clean_suite_after_detected_mutant(self):
        result = run(self.slug, "restored", self.work)
        self.assertEqual(result["outcome"], "pass", result)
        self.assertTrue(result["evidence"]["mutant_red_ids"])
        self.assertEqual(result["evidence"]["restored_red_ids"], [])

    def test_unknown_world_holds(self):
        result = run(self.slug, "not-a-world", self.work)
        self.assertEqual(result["outcome"], "hold")
        self.assertEqual(result["checks"], 0)


if __name__ == "__main__":
    unittest.main()
