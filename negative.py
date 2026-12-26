"""Finite negative control for candidate fields and recipient effects.

The input fields chosen for a receipt must separate every pair of worlds whose
required effects differ.  We use the shipped ``handshake.collision`` oracle:
projected equal inputs with unequal effects are an observed collision.
"""
from __future__ import annotations

import argparse
from itertools import combinations
import json
from pathlib import Path
from typing import Any, Iterable

from handshake import collision


def minimal_fields(rows: list[dict[str, Any]], fields: Iterable[str]) -> list[str]:
    """Return the smallest candidate-field subset with no effect collision.

    Each row contains a unique string ``world``, one ``effect``, and every
    supplied candidate field at top level. Ties follow the caller's field order.
    An empty subset is valid only if all required effects are equivalent.
    """
    if not isinstance(rows, list) or not rows:
        raise ValueError("rows must be a nonempty list")
    fields = list(fields)
    if set(fields) & {"effect", "world"}:
        raise ValueError("world labels and required effects are not observations")
    if len(set(fields)) != len(fields) or any(not isinstance(f, str) or not f for f in fields):
        raise ValueError("candidate fields must be unique nonempty strings")
    labels: set[str] = set()
    for row in rows:
        if not isinstance(row, dict) or "world" not in row or "effect" not in row:
            raise ValueError("each row needs world and effect")
        if not isinstance(row["world"], str) or not row["world"] or row["world"] in labels:
            raise ValueError("world labels must be distinct nonempty strings")
        labels.add(row["world"])
        missing = [field for field in fields if field not in row]
        if missing:
            raise ValueError(f"{row['world']} lacks candidate fields: {missing}")

    for size in range(len(fields) + 1):
        for subset in combinations(fields, size):
            projected = [
                {"world": row["world"],
                 "input": {field: row[field] for field in subset},
                 "effect": row["effect"]}
                for row in rows
            ]
            if collision(projected) is None:
                return list(subset)
    full = [
        {"world": row["world"], "input": {field: row[field] for field in fields},
         "effect": row["effect"]}
        for row in rows
    ]
    pair = collision(full)
    raise ValueError(f"candidate fields cannot distinguish required effects: {pair}")


def dispatch_worlds(distinctions: dict[str, Any],
                    lawful_controls: dict[str, Any] | None = None) -> tuple[list[dict[str, Any]], list[str]]:
    """Expand counterexamples and the shipped lawful ROOT variants."""
    pairs = distinctions.get("counterexamples")
    if not isinstance(pairs, list) or not pairs:
        raise ValueError("distinctions.json has no counterexamples")
    # Prefer current remaining stock over its redundant historical complement.
    fields = ["stock", "sent", "next_shipment", "mode", "prior_pixels"]
    worlds: list[dict[str, Any]] = []
    for index, pair in enumerate(pairs):
        required = {"sent", "stock", "prior_pixels", "next_shipment", "next_pixels"}
        if not isinstance(pair, dict) or not required <= pair.keys():
            raise ValueError(f"counterexample {index} is incomplete")
        if len(pair["sent"]) != 2 or len(pair["stock"]) != 2 or len(pair["next_pixels"]) != 2:
            raise ValueError(f"counterexample {index} is not a two-world pair")
        for side in (0, 1):
            worlds.append({
                "world": f"dispatch-{index:03d}-{side}",
                "sent": pair["sent"][side],
                "stock": pair["stock"][side],
                "prior_pixels": pair["prior_pixels"],
                "next_shipment": pair["next_shipment"],
                "mode": 0,
                "effect": pair["next_pixels"][side],
            })
    if lawful_controls is not None:
        import math
        import re
        pattern = re.compile(
            r"boxes\((\d+),\s*cartons\((\d+)\)+,\s*pitch\((\d+)\)\)\s*->\s*(\d+)"
        )
        control_count = 0
        for item in lawful_controls.get("root", {}).get("tests", []):
            match = pattern.search(item)
            if not match:
                raise ValueError(f"cannot parse lawful ROOT control: {item}")
            packed, units, mode, pixels = map(int, match.groups())
            shipment = packed + math.ceil(units / 10)
            worlds.append({
                "world": f"dispatch-lawful-root-{control_count}",
                "sent": 0,
                "stock": 24,
                "prior_pixels": 60,
                "next_shipment": shipment,
                "mode": mode,
                "effect": pixels,
            })
            control_count += 1
        for row in worlds:
            expected = ((row["stock"]-row["next_shipment"]+3)//4)*10*(row["mode"]+1)
            if expected != row["effect"]:
                raise ValueError("invalid state or scale in "+row["world"])
    return worlds, fields


def report(rows: list[dict[str, Any]], fields: list[str], claim: str) -> dict[str, Any]:
    chosen = minimal_fields(rows, fields)
    projected = [
        {"world": row["world"], "input": {field: row[field] for field in chosen},
         "effect": row["effect"]}
        for row in rows
    ]
    witness = collision(projected)
    if witness is not None:
        raise AssertionError("selected fields still collide")
    return {"claim": claim, "worlds": len(rows), "candidate_fields": fields,
            "minimal_fields": chosen, "fields_removed": [f for f in fields if f not in chosen],
            "collision": witness}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("distinctions", nargs="?", type=Path,
                        default=Path(__file__).with_name("distinctions.json"))
    args = parser.parse_args()
    data = json.loads(args.distinctions.read_text(encoding="utf-8-sig"))
    controls_path = args.distinctions.with_name("controls.json")
    controls_all = json.loads(controls_path.read_text(encoding="utf-8-sig"))
    controls = next(x for x in controls_all if x.get("slug") == "cascade10-dispatch")
    rows, fields = dispatch_worlds(data, controls)
    print(json.dumps(report(rows, fields, "dispatch pixel counterexamples"), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
