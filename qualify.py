"""Run pinned Legis mechanical Testgen and Codegen against the local ten-spec deck."""
from __future__ import annotations

import json
import multiprocessing
import os
import re
import subprocess
import sys
import time
import uuid
from pathlib import Path

from accounting import Ledger
from fetch_pins import verify

D = Path(__file__).resolve().parent
ROOT = D
P = Path(os.environ.get("PATRONS", ROOT / "runs/package/references/patrons")).resolve()
M = P / "testgen/mechanical.py"
MECHANICAL_TIMEOUT = 60
OTHER_TIMEOUT = 60

sys.path.insert(0, str(P / "legis/scripts"))



def call(where: Path, script: Path | str, *args: str | Path, ledger: Ledger | None = None,
         scope: str = "ROOT", operation: str | None = None, timeout: int | None = None) -> str:
    if str(script) == "-m":
        command = [sys.executable, "-B", "-m", *map(str, args)]
    else:
        command = [sys.executable, "-B", str(script), *map(str, args)]
    actor = "codegen" if operation=="emit" else "unittest" if operation=="discover" else "testgen"
    limit = timeout or (MECHANICAL_TIMEOUT if operation else OTHER_TIMEOUT)
    started = time.monotonic()
    env = {**os.environ, "PYTHONUTF8": "1", "PYTHONDONTWRITEBYTECODE": "1"}
    try:
        proc = subprocess.run(command, cwd=where, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                              timeout=limit, check=False, env=env)
        output = proc.stdout.decode("utf-8", "replace")
        outcome = "pass" if proc.returncode == 0 else "fail"
        if ledger is not None and operation is not None:
            ledger.append({"event_id": uuid.uuid4().hex, "actor": actor,
                           "operator": f"{actor}.mechanical.{operation}", "target": scope,
                           "outcome": outcome, "kind": "mechanical",
                           "input_tokens": 0, "output_tokens": 0, "cached_input_tokens": 0,
                           "checks": 1, "failed_checks": int(proc.returncode != 0),
                           "duration_ms": round((time.monotonic() - started) * 1000, 3),
                           "usage_id": "local-mechanical-zero-tokens"})
        if proc.returncode:
            raise RuntimeError(output[-600:])
        return output
    except subprocess.TimeoutExpired as exc:
        if ledger is not None and operation is not None:
            ledger.append({"event_id": uuid.uuid4().hex, "actor": actor,
                           "operator": f"{actor}.mechanical.{operation}", "target": scope,
                           "outcome": "hold", "kind": "mechanical",
                           "input_tokens": 0, "output_tokens": 0, "cached_input_tokens": 0,
                           "checks": 1, "failed_checks": 1,
                           "duration_ms": round((time.monotonic() - started) * 1000, 3),
                           "usage_id": "local-mechanical-zero-tokens"})
        raise RuntimeError(f"{operation or 'component'} timeout after {limit}s") from exc


def trial(spec: Path, folder: Path, status: dict) -> None:
    import slices
    text = spec.read_text(encoding="utf-8")
    manifest = slices.manifest(text, spec.stem)
    store = folder / "store"
    admitted = slices.admit(text, store, f"cascade-{slices.slug(spec.stem)}")
    if admitted["gaps"]:
        raise ValueError(admitted["gaps"])
    witnesses: list[Path] = []
    tests = folder / "tests"
    tests.mkdir()
    ledger = Ledger(folder / "ledger", silent=True)
    try:
        for card in [*manifest["cards"], "ROOT"]:
            status["at"] = card
            scope = "ROOT" if card == "ROOT" else f"card:{card}"
            destination = folder / card
            read = ["--read", *witnesses] if card == "ROOT" else []
            call(folder, M, "cases", store, scope, "--out", destination, *read,
                 ledger=ledger, scope=scope, operation="cases")
            suite = json.loads((destination / "suite.json").read_bytes())
            status["tests"][card] = {"count": len(suite["tests"]), "open": suite["open"],
                                     "blind": len(suite["never_shown"])}
            call(folder, M, "inventory", destination / "cases.json", scope, destination / "inventory.json",
                 ledger=ledger, scope=scope, operation="inventory")
            call(folder, M, "write", store, scope, "--out", tests, "--cases",
                 destination / "inventory.json", "--found", destination / "found.pickle",
                 *(["--whole"] if card == "ROOT" else []), *read,
                 ledger=ledger, scope=scope, operation="write")
            witnesses = sorted(tests.glob("*.witness.json"))
        for card in manifest["cards"]:
            status["at"] = f"emit {card}"
            request = folder / "job.json"
            request.write_text(json.dumps({"spec": str(spec), "node": card,
                                           "out": str(folder), "emit": "python"}), encoding="utf-8")
            response = json.loads(call(folder, P / "codegen/engine.py", request, ledger=ledger, operation="emit", scope=card, timeout=OTHER_TIMEOUT))
            if response.get("state") != "written" or response.get("open"):
                raise ValueError(f"Codegen did not close {card}: {response}")
        status["at"] = "suite"
        output = call(folder, "-m", "unittest", "discover", "-s", "tests", ledger=ledger, operation="discover", timeout=OTHER_TIMEOUT)
        ran = re.search(r"Ran (\d+) tests?", output)
        if ran is None:
            raise ValueError("suite run count missing")
        status["passed"] = int(ran.group(1))
        if status["passed"] != sum(row["count"] for row in status["tests"].values()):
            raise ValueError("suite count mismatch")
        if not output.strip().endswith("OK"):
            raise ValueError(output[-600:])
        status["at"] = "finished"
    finally:
        status["ledger"] = ledger.close([])


def main(argv: list[str] | None = None) -> int:
    if "fork" not in multiprocessing.get_all_start_methods():
        print(json.dumps({"outcome": "hold", "error":
                          "pinned mechanical Testgen requires multiprocessing 'fork'; run qualification on POSIX"},
                         indent=2))
        return 2
    args = list(sys.argv[1:] if argv is None else argv)
    target = (Path(args.pop(0)) if args else D / "runs" / "qualified").resolve()
    selected = set(args)
    try:
        pin = verify(P.parent.parent)
        if not pin["verified"]:
            print(json.dumps({"error": "local pinned package failed lock verification", "pins": pin}, indent=2))
            return 2
    except Exception as exc:
        print(json.dumps({"error": f"pin verification: {type(exc).__name__}: {exc}"}, indent=2))
        return 2
    target.mkdir(parents=True, exist_ok=False)
    records = []
    for spec in sorted((D / "specs").glob("*.md")):
        if selected and spec.stem not in selected:
            continue
        started = time.monotonic()
        folder = target / spec.stem
        if folder.exists():
            raise SystemExit(f"output exists; choose a fresh target: {folder}")
        folder.mkdir()
        record = {"name": spec.stem, "tests": {}, "pins_verified": True}
        try:
            trial(spec, folder, record)
        except Exception as exc:
            record["error"] = f"{type(exc).__name__}: {exc}"
        record["seconds"] = round(time.monotonic() - started, 3)
        print(record["name"], record.get("at"), record.get("passed"), record.get("seconds"),
              record.get("error", "")[-180:], flush=True)
        records.append(record)
        (target / "results.json").write_text(json.dumps(records, indent=2), encoding="utf-8")
    bad = not records or any(row.get("error") or row.get("at") != "finished" or
                             any(test["open"] for test in row["tests"].values()) for row in records)
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
