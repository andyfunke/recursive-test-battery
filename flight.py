"""Offline integrity and cross-reference verifier for Relay receipt bundles.

Only Python's standard library is used. The verifier reads the raw contract
JSONL, receipts.json, and complete.json; self-test mutates temporary copies.
"""
from __future__ import annotations

import argparse
import collections
import copy
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent.parent
DEFAULT_RELAY_DIR = Path(__file__).resolve().parent / "fixtures" / "relay"
TICKET_RE = re.compile(r"relay\d{3}\Z")


class VerificationError(ValueError):
    """A receipt bundle is malformed, incomplete, or inconsistent."""


def canonical(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), default=str).encode("utf-8")


def digest(value: Any) -> str:
    return hashlib.sha256(canonical(value)).hexdigest()


def file_digest(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def strict_object(pairs: list[tuple[str, Any]]) -> dict:
    result = {}
    for key, value in pairs:
        if key in result:
            raise VerificationError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def load_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=strict_object)
    except VerificationError:
        raise
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise VerificationError(f"cannot read JSON {path.name}: {exc}") from exc


def require(condition: bool, message: str) -> None:
    if not condition:
        raise VerificationError(message)


def read_raw_ticket_bytes(raw: bytes, ticket: str, filename: str) -> tuple[list[dict], str]:
    path_name = filename
    require(raw.endswith(b"\n"), f"truncated raw tape: missing final newline in {filename}")
    physical = raw.splitlines()
    require(bool(physical), f"empty raw tape: {filename}")
    records: list[dict] = []
    prior_line_hash = None
    keys: set[str] = set()
    exchange_names: set[tuple[str, str]] = set()
    for number, line in enumerate(physical, 1):
        require(bool(line), f"blank JSONL record at {filename}:{number}")
        try:
            envelope = json.loads(line, object_pairs_hook=strict_object)
        except VerificationError as exc:
            raise VerificationError(f"bad JSONL at {path_name}:{number}: {exc}") from exc
        except (UnicodeError, json.JSONDecodeError) as exc:
            raise VerificationError(f"bad JSONL at {path_name}:{number}: {exc}") from exc
        require(isinstance(envelope, dict), f"JSONL envelope is not an object at {path_name}:{number}")
        require(set(envelope) == {"prev", "key", "record"},
                f"unexpected envelope fields at {path_name}:{number}")
        require(envelope["prev"] == prior_line_hash,
                f"chain mismatch at {path_name}:{number}")
        record = envelope["record"]
        require(isinstance(record, dict), f"missing contract record at {path_name}:{number}")
        require(record.get("schema") == "contract.receipt/v1",
                f"wrong receipt schema at {path_name}:{number}")
        require(envelope["key"] == digest(record), f"record digest mismatch at {path_name}:{number}")
        require(canonical(envelope) == line, f"non-canonical or rewritten JSONL at {path_name}:{number}")
        require(envelope["key"] not in keys, f"duplicate record key at {path_name}:{number}")
        keys.add(envelope["key"])
        occurrence = record.get("occurrence")
        require(isinstance(occurrence, dict), f"missing occurrence at {path_name}:{number}")
        require(occurrence.get("run") == ticket,
                f"wrong run at {path_name}:{number}: expected {ticket}, got {occurrence.get('run')!r}")
        exchange, name = record.get("exchange"), record.get("name")
        require(isinstance(exchange, str) and exchange and isinstance(name, str) and name,
                f"missing exchange/name at {path_name}:{number}")
        identity = (exchange, name)
        require(identity not in exchange_names,
                f"duplicate contract in exchange at {path_name}:{number}: {exchange} {name}")
        exchange_names.add(identity)
        records.append(record)
        prior_line_hash = file_digest(line)
    return records, prior_line_hash


def read_raw_ticket(folder: Path, ticket: str) -> tuple[list[dict], str]:
    path = folder / f"{ticket}.jsonl"
    try:
        raw = path.read_bytes()
    except OSError as exc:
        raise VerificationError(f"missing raw tape {path.name}: {exc}") from exc
    return read_raw_ticket_bytes(raw, ticket, path.name)


def counter(mapping: collections.Counter) -> dict:
    return dict(sorted(mapping.items()))


def check_summary(ticket: str, summary: dict, records: list[dict], head: str,
                  dispatches: list[dict]) -> dict:
    require(summary.get("ticket") == ticket, f"summary ticket mismatch for {ticket}")
    require(summary.get("head") == head, f"stale summary head for {ticket}")
    require(summary.get("contracts") == len(records), f"contract count mismatch for {ticket}")
    exchanges = {record["exchange"] for record in records}
    require(summary.get("exchanges") == len(exchanges), f"exchange count mismatch for {ticket}")
    require(summary.get("timestamped") == sum(type(record.get("at_ms")) is int for record in records),
            f"timestamp count mismatch for {ticket}")

    verdicts = collections.Counter(record.get("verdict") for record in records)
    holds = collections.Counter(record.get("name") for record in records if record.get("verdict") == "HOLD")
    hold_reasons = collections.Counter(record.get("reason") for record in records
                                       if record.get("verdict") == "HOLD" and record.get("reason"))
    fails = collections.Counter(record.get("name") for record in records if record.get("verdict") == "FAIL")
    for field, expected in (("verdicts", counter(verdicts)), ("holds", counter(holds)),
                            ("hold_reasons", counter(hold_reasons)), ("fails", counter(fails))):
        require(summary.get(field) == expected, f"{field} summary mismatch for {ticket}")

    require(isinstance(dispatches, list), f"dispatch summary is not a list for {ticket}")
    run_records = {record["exchange"]: record for record in records if record.get("name") == "R.run"}
    seen: set[str] = set()
    bound_counts: collections.Counter = collections.Counter()
    outcome_counts: collections.Counter = collections.Counter()
    request_count = reply_count = timed_count = matched_count = 0
    by_exchange: dict[str, list[dict]] = collections.defaultdict(list)
    for record in records:
        by_exchange[record["exchange"]].append(record)
    for item in dispatches:
        require(isinstance(item, dict), f"malformed dispatch item for {ticket}")
        exchange = item.get("exchange")
        require(isinstance(exchange, str) and exchange,
                f"dispatch item missing exchange for {ticket}")
        require(exchange not in seen, f"duplicate dispatch exchange for {ticket}: {exchange}")
        seen.add(exchange)
        run_record = run_records.get(exchange)
        require(run_record is not None, f"dispatch has no raw R.run contract for {ticket}: {exchange}")
        occurrence, ran = run_record["occurrence"], run_record.get("ran")
        require(isinstance(ran, dict), f"dispatch has no raw run outcome for {ticket}: {exchange}")
        phase = occurrence.get("phase")
        operator = "ada.checkpoint" if phase in ("select", "review", "admit") else occurrence.get("operator")
        require(item.get("actor") == ran.get("patron"), f"dispatch actor mismatch for {ticket}: {exchange}")
        require(item.get("operator") == operator, f"dispatch operator mismatch for {ticket}: {exchange}")
        require(item.get("outcome") == ran.get("outcome"), f"dispatch outcome mismatch for {ticket}: {exchange}")
        siblings = by_exchange[exchange]
        bound = next((row.get("verdict") for row in siblings if row.get("name") == "R.bound"), None)
        require(item.get("bound") == bound, f"dispatch bound mismatch for {ticket}: {exchange}")
        refs = run_record.get("refs") or {}
        request_ref, reply_ref = refs.get("request"), refs.get("reply")
        require(item.get("request") is (request_ref is not None),
                f"dispatch request presence mismatch for {ticket}: {exchange}")
        require(item.get("reply") is (reply_ref is not None),
                f"dispatch reply presence mismatch for {ticket}: {exchange}")
        require(item.get("request_sha") == request_ref, f"stale dispatch request reference for {ticket}: {exchange}")
        require(item.get("reply_sha") == reply_ref, f"stale dispatch reply reference for {ticket}: {exchange}")
        require(item.get("matched") is True, f"unmatched dispatch for {ticket}: {exchange}")
        require(type(item.get("timed")) is bool, f"missing timed flag for {ticket}: {exchange}")
        require(type(item.get("start")) in (float, int) and type(item.get("end")) in (float, int)
                and item["end"] >= item["start"], f"invalid dispatch timing for {ticket}: {exchange}")
        require(type(item.get("receipt_ms")) is int and item["receipt_ms"] == run_record.get("at_ms"),
                f"dispatch receipt time mismatch for {ticket}: {exchange}")
        bound_counts[bound] += 1
        outcome_counts[ran.get("outcome")] += 1
        request_count += request_ref is not None
        reply_count += reply_ref is not None
        timed_count += item["timed"]
        matched_count += item["matched"]

    expected_counts = {
        "dispatches": len(dispatches), "distinct": len(seen), "matched": matched_count,
        "timed": timed_count, "request": request_count, "reply": reply_count,
    }
    for field, expected in expected_counts.items():
        require(summary.get(field) == expected, f"{field} summary mismatch for {ticket}")
    require(summary.get("bound") == counter(bound_counts), f"bound summary mismatch for {ticket}")
    require(summary.get("outcomes") == counter(outcome_counts), f"outcomes summary mismatch for {ticket}")
    return {"ticket": ticket, "contracts": len(records), "exchanges": len(exchanges),
            "dispatches": len(dispatches), "head": head}


def verify_data(relay_dir: str, complete: dict, receipts: list,
                tapes: dict[str, bytes]) -> dict:
    """Verify an in-memory bundle copy (also used by corruption self-tests)."""
    require(isinstance(complete, dict) and isinstance(complete.get("tickets"), list),
            "complete.json has no ticket list")
    require(isinstance(receipts, list), "receipts.json is not a list")
    tickets = complete["tickets"]
    require(tickets and all(isinstance(ticket, str) and TICKET_RE.fullmatch(ticket) for ticket in tickets),
            "complete.json contains an invalid ticket")
    require(len(tickets) == len(set(tickets)), "complete.json contains duplicate tickets")
    by_ticket = {}
    for entry in receipts:
        require(isinstance(entry, dict) and isinstance(entry.get("summary"), dict),
                "receipts.json has a malformed entry")
        ticket = entry["summary"].get("ticket")
        require(isinstance(ticket, str) and ticket not in by_ticket,
                "receipts.json has a missing or duplicate ticket")
        by_ticket[ticket] = entry
    require(set(by_ticket) == set(tickets), "complete.json and receipts.json ticket sets differ")

    results = []
    for ticket in tickets:
        require(ticket in tapes, f"missing raw tape {ticket}.jsonl")
        records, head = read_raw_ticket_bytes(tapes[ticket], ticket, f"{ticket}.jsonl")
        entry = by_ticket[ticket]
        result = check_summary(ticket, entry["summary"], records, head, entry.get("dispatch"))
        results.append(result)
    return {"relay_dir": relay_dir, "tickets": results,
            "seconds": complete.get("seconds"), "total_contracts": sum(r["contracts"] for r in results),
            "total_dispatches": sum(r["dispatches"] for r in results)}


def verify_bundle(relay_dir: Path) -> dict:
    """Read the bundle from disk and verify it without writing any files."""
    relay_dir = relay_dir.resolve()
    complete = load_json(relay_dir / "complete.json")
    receipts = load_json(relay_dir / "receipts.json")
    require(isinstance(complete, dict) and isinstance(complete.get("tickets"), list),
            "complete.json has no ticket list")
    tapes = {}
    for ticket in complete["tickets"]:
        path = relay_dir / f"{ticket}.jsonl"
        try:
            tapes[ticket] = path.read_bytes()
        except OSError as exc:
            raise VerificationError(f"missing raw tape {path.name}: {exc}") from exc
    return verify_data(str(relay_dir), complete, receipts, tapes)


def write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n",
                    encoding="utf-8")


def rebuild_tape(envelopes: list[dict]) -> tuple[bytes, str]:
    """Re-key a deliberately edited tape so semantic checks, not stale hashes, catch it."""
    prior = None
    lines = []
    for envelope in envelopes:
        record = envelope["record"]
        envelope["prev"] = prior
        envelope["key"] = digest(record)
        raw_line = canonical(envelope)
        lines.append(raw_line)
        prior = file_digest(raw_line)
    return b"\n".join(lines) + b"\n", prior or ""


def self_test(relay_dir: Path) -> dict:
    """Check in-memory copies: one lawful control and five realistic corruptions."""
    relay_dir = relay_dir.resolve()
    outcomes = []
    complete = load_json(relay_dir / "complete.json")
    source_receipts = load_json(relay_dir / "receipts.json")
    source_tapes = {ticket: (relay_dir / f"{ticket}.jsonl").read_bytes()
                    for ticket in complete["tickets"]}
    clean_result = verify_data(str(relay_dir) + " [clean control copy]", copy.deepcopy(complete),
                               copy.deepcopy(source_receipts), dict(source_tapes))
    outcomes.append({"case": "clean control", "result": "PASS",
                     "contracts": clean_result["total_contracts"],
                     "dispatches": clean_result["total_dispatches"]})
    cases = ("missing_record", "truncated_record", "wrong_run", "stale_reference", "duplicate_exchange")
    for label in cases:
        complete_copy = copy.deepcopy(complete)
        receipts = copy.deepcopy(source_receipts)
        tapes = dict(source_tapes)
        ticket = "relay251"
        entry = next(row for row in receipts if row["summary"]["ticket"] == ticket)

        if label == "missing_record":
            lines = tapes[ticket].splitlines(keepends=True)
            require(len(lines) > 3, "test fixture has too few rows")
            del lines[len(lines) // 2]
            tapes[ticket] = b"".join(lines)
            expected = "chain mismatch"
        elif label == "truncated_record":
            tapes[ticket] = tapes[ticket][:-18]
            expected = "truncated raw tape"
        elif label == "wrong_run":
            envelopes = [json.loads(line) for line in tapes[ticket].decode("utf-8").splitlines()]
            envelopes[0]["record"]["occurrence"]["run"] = "relay252"
            tapes[ticket], new_head = rebuild_tape(envelopes)
            entry["summary"]["head"] = new_head
            expected = "wrong run"
        elif label == "stale_reference":
            entry["dispatch"][0]["request_sha"] = "0" * 64
            expected = "stale dispatch request reference"
        else:
            entry["dispatch"].append(dict(entry["dispatch"][0]))
            entry["summary"]["dispatches"] += 1
            expected = "duplicate dispatch exchange"

        try:
            verify_data(str(relay_dir) + f" [{label} copy]", complete_copy, receipts, tapes)
        except VerificationError as exc:
            message = str(exc)
            require(expected in message, f"{label} failed for unexpected reason: {message}")
            outcomes.append({"case": label, "result": "REJECTED", "reason": message})
        else:
            raise VerificationError(f"self-test corruption was accepted: {label}")
    return {"result": "PASS", "cases": outcomes}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("verify", "self-test"))
    parser.add_argument("--relay-dir", type=Path, default=DEFAULT_RELAY_DIR)
    args = parser.parse_args(argv)
    try:
        result = verify_bundle(args.relay_dir) if args.command == "verify" else self_test(args.relay_dir)
    except VerificationError as exc:
        print(json.dumps({"result": "FAIL", "error": str(exc)}, sort_keys=True))
        return 1
    print(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
