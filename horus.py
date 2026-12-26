"""Offline Horus invocation telemetry ingestion.

This module reads receipt bundles without printing record content. It verifies
hash chains before yielding invocation events and never guesses token counts.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any, Iterator


class TelemetryError(ValueError):
    """Input receipt data is malformed, incomplete, or inconsistent."""


def _canonical(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), default=str).encode("utf-8")


def _sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _strict_object(pairs: list[tuple[str, Any]]) -> dict:
    result = {}
    for key, value in pairs:
        if key in result:
            raise TelemetryError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def _json(raw: str | bytes, label: str) -> Any:
    try:
        return json.loads(raw, object_pairs_hook=_strict_object)
    except TelemetryError:
        raise
    except (json.JSONDecodeError, UnicodeError) as exc:
        raise TelemetryError(f"invalid JSON in {label}") from exc


def _read_json(path: Path) -> Any:
    try:
        return _json(path.read_bytes(), path.name)
    except OSError as exc:
        raise TelemetryError(f"cannot read {path.name}") from exc


def _parse_tape(raw: bytes, label: str, expected_run: str | None = None,
                expected_head: str | None = None) -> list[dict]:
    if not raw.endswith(b"\n"):
        raise TelemetryError(f"truncated tape: {label}")
    prior = None
    rows: list[dict] = []
    seen_keys: set[str] = set()
    for number, line in enumerate(raw.splitlines(), 1):
        if not line:
            raise TelemetryError(f"blank tape row: {label}:{number}")
        envelope = _json(line, f"{label}:{number}")
        if not isinstance(envelope, dict) or set(envelope) != {"prev", "key", "record"}:
            raise TelemetryError(f"bad envelope: {label}:{number}")
        if envelope["prev"] != prior:
            raise TelemetryError(f"chain mismatch: {label}:{number}")
        record = envelope["record"]
        if not isinstance(record, dict):
            raise TelemetryError(f"missing record: {label}:{number}")
        if envelope["key"] != hashlib.sha256(_canonical(record)).hexdigest():
            raise TelemetryError(f"record hash mismatch: {label}:{number}")
        if _canonical(envelope) != line:
            raise TelemetryError(f"noncanonical row: {label}:{number}")
        if envelope["key"] in seen_keys:
            raise TelemetryError(f"duplicate record key: {label}:{number}")
        seen_keys.add(envelope["key"])
        run = (record.get("occurrence") or {}).get("run")
        if expected_run is not None and run is not None and run != expected_run:
            raise TelemetryError(f"wrong run id: {label}:{number}")
        rows.append(record)
        prior = _sha(line)
    if expected_head is not None and prior != expected_head:
        raise TelemetryError(f"stale receipt head: {label}")
    return rows


def _read_tape(path: Path, expected_run: str | None = None,
               expected_head: str | None = None) -> list[dict]:
    try:
        raw = path.read_bytes()
    except OSError as exc:
        raise TelemetryError(f"cannot read {path.name}") from exc
    return _parse_tape(raw, path.name, expected_run, expected_head)


def _number(value: Any) -> int | None:
    return value if type(value) is int and value >= 0 else None


def _duration(record: dict, dispatch: dict | None) -> float | None:
    ran = record.get("ran") if isinstance(record.get("ran"), dict) else {}
    start, end = ran.get("start_ms"), ran.get("end_ms")
    if isinstance(start, (int, float)) and isinstance(end, (int, float)) and end >= start:
        return float(end - start)
    if dispatch:
        start, end = dispatch.get("start"), dispatch.get("end")
        if (type(start) in (int, float) and type(end) in (int, float) and end >= start):
            return float((end - start) * 1000)
    return None


def _classify(record: dict, dispatch: dict | None) -> tuple[str, bool | None, str]:
    ran = record.get("ran") if isinstance(record.get("ran"), dict) else {}
    raw = ran.get("outcome")
    if raw is None and dispatch:
        raw = dispatch.get("outcome")
    verdict = str(record.get("verdict", "")).upper()
    accepted = record.get("accepted")
    if type(accepted) is not bool and dispatch:
        accepted = dispatch.get("accepted")
    if type(accepted) is not bool:
        accepted = None
    token = str(raw or "").strip().lower()
    if accepted is True or token in {"accepted", "qualified", "admitted"}:
        return "pass", True, str(raw or "accepted")
    if verdict == "FAIL" or token in {"failed", "failure", "error", "rejected"}:
        return "fail", False if accepted is None else accepted, str(raw or verdict)
    if verdict == "HOLD" or token in {"hold", "held", "deferred"}:
        return "hold", accepted, str(raw or verdict)
    if verdict == "PASS" or token in {"returned", "success", "succeeded", "ok"}:
        return "pass", accepted, str(raw or verdict)
    return "unknown", accepted, str(raw or "unknown")


def _kind(record: dict, actor: str, operator: str) -> str:
    ran = record.get("ran") if isinstance(record.get("ran"), dict) else {}
    mode = str(ran.get("mode", "")).lower()
    if mode == "rule" or record.get("by_rule") is not None or operator.lower().startswith("rule:"):
        return "rule"
    if mode in {"library", "script", "shell", "subprocess", "command"}:
        return "mechanical"
    if any(word in mode for word in ("worker", "agent", "patron")):
        return "patron"
    if actor or operator:
        return "patron" if mode in {"library", "call", "api"} else "unknown"
    return "unknown"


def _event(ticket: str, record: dict, dispatch: dict | None) -> dict:
    ran = record.get("ran") if isinstance(record.get("ran"), dict) else {}
    occurrence = record.get("occurrence") if isinstance(record.get("occurrence"), dict) else {}
    mode = str(ran.get("mode", "")).lower()
    recipient = ran.get("patron") or record.get("taker")
    if mode in {"library", "script", "shell", "subprocess", "command", "worker", "agent", "patron"}:
        actor_value = recipient
    else:
        actor_value = (dispatch or {}).get("actor") or recipient
    actor = str(actor_value or "unknown")
    initiator = str(record.get("giver") or "unknown")
    operator = str((dispatch or {}).get("operator") or occurrence.get("operator") or record.get("exchange") or "unknown")
    target = ran.get("node") or occurrence.get("scope") or occurrence.get("address") or recipient
    exchange = record.get("exchange")
    event_id = f"{ticket}:{exchange or _sha(_canonical(record))}"
    outcome, accepted, raw_outcome = _classify(record, dispatch)
    mode = ran.get("mode")
    return {
        "event_id": event_id,
        "actor": actor,
        "operator": operator,
        "target": str(target) if target is not None else None,
        "kind": _kind(record, actor, operator),
        "outcome": outcome,
        "duration_ms": _duration(record, dispatch),
        "input_tokens": _number(ran.get("input_tokens", record.get("input_tokens"))),
        "output_tokens": _number(ran.get("output_tokens", record.get("output_tokens"))),
        "ticket": ticket,
        "exchange": exchange,
        "recipient": recipient,
        "initiator": initiator,
        "raw_outcome": raw_outcome,
        "accepted": accepted,
        "consumed": next((v for v in (record.get("consumed"),ran.get("consumed"),
                                       (dispatch or {}).get("consumed")) if type(v) is bool),None),
        "returned": raw_outcome.lower() in {"returned", "success", "succeeded", "ok"},
        "mode": mode,
        "verdict": record.get("verdict"),
        "timestamp_ms": record.get("at_ms") if type(record.get("at_ms")) is int else None,
    }


def _dispatch_index(receipts: Any, ticket: str | None = None) -> dict[str, dict]:
    result: dict[str, dict] = {}
    if not isinstance(receipts, list):
        raise TelemetryError("receipts.json must be a list")
    for entry in receipts:
        if not isinstance(entry, dict) or not isinstance(entry.get("summary"), dict):
            raise TelemetryError("malformed receipt entry")
        summary = entry["summary"]
        current = summary.get("ticket")
        if ticket is not None and current != ticket:
            continue
        dispatches = entry.get("dispatch")
        if not isinstance(dispatches, list):
            raise TelemetryError("receipt dispatch list missing")
        for item in dispatches:
            if not isinstance(item, dict) or not isinstance(item.get("exchange"), str):
                raise TelemetryError("malformed dispatch item")
            if item["exchange"] in result:
                raise TelemetryError("duplicate dispatch exchange")
            result[item["exchange"]] = item
    return result


def _relay_events(folder: Path) -> list[dict]:
    complete = _read_json(folder / "complete.json")
    receipts = _read_json(folder / "receipts.json")
    tapes = {}
    if isinstance(complete, dict) and isinstance(complete.get("tickets"), list):
        for ticket in complete["tickets"]:
            try:
                tapes[ticket] = (folder / f"{ticket}.jsonl").read_bytes()
            except OSError as exc:
                raise TelemetryError(f"cannot read {ticket}.jsonl") from exc
    return _relay_events_data(complete, receipts, tapes)


def _relay_events_data(complete: Any, receipts: Any,
                       tapes: dict[str, bytes]) -> list[dict]:
    """Validate and decode Relay data from memory (also enables portable tests)."""
    if not isinstance(complete, dict) or not isinstance(complete.get("tickets"), list):
        raise TelemetryError("complete.json has no ticket list")
    if not isinstance(receipts, list):
        raise TelemetryError("receipts.json must be a list")
    summaries = {}
    for entry in receipts:
        summary = entry.get("summary") if isinstance(entry, dict) else None
        if not isinstance(summary, dict) or not isinstance(summary.get("ticket"), str):
            raise TelemetryError("malformed receipt summary")
        ticket = summary["ticket"]
        if ticket in summaries:
            raise TelemetryError("duplicate receipt ticket")
        summaries[ticket] = summary
    if set(summaries) != set(complete["tickets"]):
        raise TelemetryError("complete and receipt ticket sets differ")
    out = []
    seen = set()
    for ticket in complete["tickets"]:
        summary = summaries[ticket]
        if ticket not in tapes:
            raise TelemetryError(f"missing raw tape {ticket}.jsonl")
        rows = _parse_tape(tapes[ticket], f"{ticket}.jsonl", ticket, summary.get("head"))
        dispatches = _dispatch_index(receipts, ticket)
        for record in rows:
            if record.get("name") != "R.run":
                continue
            exchange = record.get("exchange")
            dispatch = dispatches.get(exchange)
            event = _event(ticket, record, dispatch)
            if event["event_id"] in seen:
                raise TelemetryError("duplicate invocation event id")
            seen.add(event["event_id"])
            out.append(event)
    return out


def _run_folder(folder: Path) -> list[dict]:
    run_file = folder / "run.json"
    if not run_file.is_file():
        raise TelemetryError("run.json is missing")
    run_data = _read_json(run_file)
    if not isinstance(run_data, dict):
        raise TelemetryError("run.json must be an object")
    run_id = run_data.get("run_id") or run_data.get("id")
    if not isinstance(run_id, str):
        identity = run_data.get("identity")
        if isinstance(identity, dict):
            run_id = identity.get("execution")
    records_path = folder / "receipts" / "records.jsonl"
    if not records_path.is_file():
        records_path = folder / "records.jsonl"
    receipt_path = folder / "receipts.json"
    if not receipt_path.is_file():
        receipt_path = folder / "receipts" / "receipts.json"
    receipt_items = _read_json(receipt_path) if receipt_path.is_file() else []
    dispatches = _dispatch_index(receipt_items) if receipt_items else {}
    records = _read_tape(records_path, run_id)
    events = []
    seen = set()
    for record in records:
        if record.get("name") != "R.run":
            continue
        occurrence = record.get("occurrence") if isinstance(record.get("occurrence"), dict) else {}
        ticket = occurrence.get("run") or run_id or folder.name
        exchange = record.get("exchange")
        event = _event(str(ticket), record, dispatches.get(exchange))
        if event["event_id"] in seen:
            raise TelemetryError("duplicate invocation event id")
        seen.add(event["event_id"])
        events.append(event)
    return events


def events(path: Path) -> Iterator[dict]:
    """Yield one event per recorded invocation after validating the raw receipt chain.

    `path` may be a Relay archive folder (complete.json, receipts.json, ticket JSONL)
    or a run folder containing run.json and receipts/records.jsonl.
    """
    folder = Path(path)
    if not folder.is_dir():
        raise TelemetryError("input path must be a directory")
    if (folder / "complete.json").is_file() and (folder / "receipts.json").is_file():
        yield from _relay_events(folder)
    else:
        yield from _run_folder(folder)
