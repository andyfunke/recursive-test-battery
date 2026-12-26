"""Tests for Horus invocation telemetry ingestion."""
from __future__ import annotations

import hashlib
import os
import importlib.util
import unittest
from pathlib import Path

import horus

ROOT = Path(__file__).resolve().parents[1]
RELAY = Path(os.environ.get("RELAY_ARCHIVE", Path(__file__).resolve().parent / "runs" / "relay25"))
FIXTURE = Path(__file__).resolve().parent / "fixtures" / "relay"


class HorusTests(unittest.TestCase):
    def test_synthetic_relay_fixture(self):
        result = list(horus.events(FIXTURE))
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["ticket"], "relay251")
        self.assertEqual(result[0]["actor"], "worker-1")
        self.assertEqual(result[0]["operator"], "horus.swarm_dispatch")
        self.assertEqual(result[0]["kind"], "patron")
        self.assertEqual(result[0]["outcome"], "pass")
        self.assertTrue(result[0]["returned"])
        self.assertIsNone(result[0]["accepted"])
        self.assertEqual(result[0]["input_tokens"], 0)
        self.assertEqual(result[0]["output_tokens"], 4)

    def test_original_flight_self_test_fixture(self):
        path = Path(__file__).resolve().parent / "flight.py"
        spec = importlib.util.spec_from_file_location("cascade_flight", path)
        self.assertIsNotNone(spec and spec.loader)
        flight = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(flight)
        result = flight.self_test(FIXTURE)
        self.assertEqual(result["result"], "PASS")
        self.assertEqual(len(result["cases"]), 6)
        self.assertEqual(result["cases"][0]["case"], "clean control")
        self.assertTrue(all(row["result"] in {"PASS", "REJECTED"}
                            for row in result["cases"]))

    def test_real_relay25_archive(self):
        if not RELAY.is_dir():
            self.skipTest("local Relay25 archive is not present")
        result = list(horus.events(RELAY))
        self.assertEqual(len(result), 1148)
        self.assertEqual(len({e["event_id"] for e in result}), len(result))
        self.assertTrue(all(e["event_id"] and e["actor"] and e["operator"] for e in result))
        self.assertTrue(any(e["returned"] is True for e in result))
        self.assertTrue(any(e["accepted"] is None for e in result))
        self.assertTrue(all(e["input_tokens"] is None and e["output_tokens"] is None for e in result))
        self.assertTrue(any(e["duration_ms"] is not None for e in result))

    def test_synthetic_run_records_and_unknowns(self):
        record = {
            "schema": "contract.receipt/v1", "exchange": "x/1", "name": "R.run",
            "giver": "horus", "taker": "worker-1", "verdict": "PASS", "at_ms": 1000,
            "occurrence": {"run": "r1", "operator": "horus.swarm_dispatch", "scope": "Job/A"},
            "ran": {"patron": "worker-1", "mode": "worker", "outcome": "returned",
                    "ran": True, "start_ms": 10, "end_ms": 35,
                    "input_tokens": 0, "output_tokens": 7},
        }
        envelope = {"prev": None, "key": hashlib.sha256(horus._canonical(record)).hexdigest(), "record": record}
        line = horus._canonical(envelope)
        rows = horus._parse_tape(line + b"\n", "synthetic.jsonl", "r1")
        got = horus._event("r1", rows[0], None)
        self.assertEqual(got["actor"], "worker-1")
        self.assertEqual(got["initiator"], "horus")
        self.assertEqual(got["operator"], "horus.swarm_dispatch")
        self.assertEqual(got["recipient"], "worker-1")
        self.assertEqual(got["kind"], "patron")
        self.assertEqual(got["outcome"], "pass")
        self.assertTrue(got["returned"])
        self.assertIsNone(got["accepted"])
        self.assertEqual(got["duration_ms"], 25.0)
        self.assertEqual(got["input_tokens"], 0)
        self.assertEqual(got["output_tokens"], 7)

    def test_kind_and_operator_fallbacks(self):
        base = {"exchange": "x/1", "giver": "horus", "taker": "worker-1",
                "occurrence": {}, "verdict": "PASS", "ran": {"patron": "worker-1"}}
        library = dict(base, ran={"patron": "worker-1", "mode": "library", "outcome": "returned"})
        script = dict(base, ran={"patron": "worker-1", "mode": "script", "outcome": "returned"})
        worker = dict(base, ran={"patron": "worker-1", "mode": "worker", "outcome": "returned"})
        rule = dict(base, by_rule="code first", ran={"patron": "worker-1", "outcome": "ruled"})
        self.assertEqual(horus._event("r", library, None)["kind"], "mechanical")
        self.assertEqual(horus._event("r", script, None)["kind"], "mechanical")
        self.assertEqual(horus._event("r", worker, None)["kind"], "patron")
        self.assertTrue(horus._event("r",dict(worker,consumed=True),None)["consumed"])
        self.assertIsNone(horus._event("r",worker,None)["consumed"])
        ruled = horus._event("r", rule, None)
        self.assertEqual(ruled["kind"], "rule")
        self.assertEqual(ruled["operator"], "x/1")
        self.assertEqual(ruled["actor"], "worker-1")

    def test_chain_corruption_rejected(self):
        record = {"schema": "contract.receipt/v1", "exchange": "x", "name": "R.run",
                  "occurrence": {"run": "r"}, "ran": {"outcome": "returned"}}
        envelope = {"prev": None, "key": hashlib.sha256(horus._canonical(record)).hexdigest(), "record": record}
        line = horus._canonical(envelope)
        with self.assertRaises(horus.TelemetryError):
            horus._parse_tape(line + b"!\n", "broken.jsonl", "r")


if __name__ == "__main__":
    unittest.main()
