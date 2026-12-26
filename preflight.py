#!/usr/bin/env python3
"""Read-only Jacquard spec preflight against the materialized Legis/Testgen pins.

Admission writes its normal AST into a temporary workspace directory, which is removed
before exit. It does not touch the spec or run any generated suite or model.
"""
from __future__ import annotations

import argparse
import contextlib
import importlib
import io
import json
import shutil
import sys
from uuid import uuid4
from pathlib import Path


import os
ROOT = Path(__file__).resolve().parent
PATRONS = Path(os.environ.get('PATRONS', ROOT/'runs/package/references/patrons')).resolve()
LEGIS = PATRONS / "legis" / "scripts"
TESTGEN = PATRONS / "testgen"


def _load_pins():
    # These modules use sibling imports; retain each pinned source directory on sys.path.
    for path in (str(TESTGEN), str(LEGIS)):
        if path not in sys.path:
            sys.path.insert(0, path)
    sys.dont_write_bytecode = True
    slices = importlib.import_module("slices")
    declarants = importlib.import_module("declarants")
    mechanical = importlib.import_module("mechanical")
    return slices, declarants, mechanical


def _ports(text, slices):
    found = []
    for piece in slices.split(text):
        if piece.get("kind") == "row" and piece.get("columns", [None])[0] == "Port":
            row = piece.get("row", [])
            found.append({"name": row[0] if row else "", "producer": slices.column(piece, "producer"),
                          "consumer": slices.column(piece, "consumer"),
                          "operations": slices.column(piece, "operations")})
    return found


def inspect_spec(path: Path, slices, declarants, mechanical) -> dict:
    item = {"spec": str(path.resolve()), "status": "error", "gaps": [],
            "cards": [], "ports": [], "mechanical": {}}
    try:
        text = path.read_text(encoding="utf-8")
        manifest = slices.manifest(text, path.stem)
        item["cards"] = manifest["cards"]
        item["edges"] = manifest["crossings"]
        item["ports"] = _ports(text, slices)
        # admit() is the authoritative slice/gap check. Its Store is disposable.
        # Keep the temporary Store inside the workspace. Direct mkdir preserves normal
        # inherited ACLs here; tempfile may set Windows permissions the sandbox cannot write.
        tmp = ROOT / f".preflight-{uuid4().hex}"
        tmp.mkdir()
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                admitted = slices.admit(text, tmp, f"cascade-{slices.slug(path.stem)}")
            item["gaps"].extend(admitted.get("gaps", []))
            for scope in (f"card:{card}" for card in manifest["cards"]):
                try:
                    book = mechanical.opened(tmp, scope)
                    opens = book.get("open", [])
                    ops = book.get("ops", {})
                    item["mechanical"][scope] = {
                        "eligible": not opens and bool(ops or book.get("joins")),
                        "operations": sorted(ops), "joins": sorted(book.get("joins", {})),
                        "gaps": [str(g[-1]) if isinstance(g, (tuple, list)) and g else str(g)
                                 for g in opens],
                    }
                    item["gaps"].extend(f"{scope}: {g}" for g in item["mechanical"][scope]["gaps"])
                except (Exception, SystemExit) as exc:
                    item["mechanical"][scope] = {"eligible": False, "operations": [], "joins": [],
                                                 "gaps": [f"{type(exc).__name__}: {exc}"]}
                    item["gaps"].append(f"{scope}: mechanical parse: {type(exc).__name__}: {exc}")
            item["mechanical"]["ROOT"] = {
                "eligible": None, "status": "deferred",
                "reason": "ROOT eligibility depends on settled card epochs; this preflight does not fabricate settlements or run a build.",
            }
        finally:
            shutil.rmtree(tmp)
        item["gaps"] = sorted(set(item["gaps"]))
        item["status"] = "ready" if not item["gaps"] and all(
            result.get("eligible") is True for scope, result in item["mechanical"].items()
            if scope != "ROOT") else "gaps"
    except Exception as exc:
        item["gaps"].append(f"{type(exc).__name__}: {exc}")
    return item


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("specs", nargs="*", type=Path,
                        help="spec files; defaults to Cascade/specs/*.md")
    args = parser.parse_args(argv)
    specs = args.specs or sorted((ROOT / "specs").glob("*.md"))
    if not specs:
        print(json.dumps({"validator": "Cascade Jacquard preflight", "read_only": True,
                          "spec_count": 0, "status": "no_specs", "specs": []}, indent=2))
        return 2
    slices, declarants, mechanical = _load_pins()
    results = [inspect_spec(path, slices, declarants, mechanical) for path in specs]
    print(json.dumps({"validator": "Cascade Jacquard preflight", "read_only": True,
                      "spec_count": len(results), "specs": results}, indent=2, ensure_ascii=False))
    return 0 if all(result["status"] == "ready" for result in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())

