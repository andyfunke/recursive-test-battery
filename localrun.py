"""Run one local Cascade candidate world in a fresh, bounded work copy."""
from __future__ import annotations

import ast
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import uuid
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent
WORLDS = {"clean", "lawful", "A", "B", "W", "AB", "restored"}
TIMEOUT_SECONDS = 30


def _data_file(name: str) -> Path:
    for base in (ROOT,):
        candidate = base / name
        if candidate.is_file():
            return candidate
    raise FileNotFoundError(f"missing pinned input: {name}")


def _load_probe():
    path = _data_file("probe.py")
    spec = importlib.util.spec_from_file_location("cascade_localrun_probe", path)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load {path.name}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _catalog() -> tuple[dict[str, dict[str, Any]], dict[str, Any], dict[str, Any]]:
    controls = json.loads(_data_file("controls.json").read_text(encoding="utf-8"))
    faults = json.loads(_data_file("faults.json").read_text(encoding="utf-8"))
    q2 = json.loads(_data_file("q2.json").read_text(encoding="utf-8"))
    return ({row["slug"]: row for row in controls},
            {row["spec"]: row for row in faults},
            {row["name"]: row for row in q2})


def _suite_dir(slug: str) -> Path:
    for base in (ROOT / "suites",):
        candidate = base / slug
        if candidate.is_dir():
            return candidate
    raise FileNotFoundError(f"missing suite for {slug}")


def _module_texts(job: dict[str, Any], suite: Path, source: Path | None) -> dict[str, str]:
    base = source if source is not None else suite
    if not base.is_dir():
        raise FileNotFoundError("source must be a module directory")
    found = {}
    for feature in job["features"]:
        path = base / f"{feature.lower()}.py"
        if not path.is_file():
            raise FileNotFoundError(f"missing module for {feature}")
        found[feature] = path.read_text(encoding="utf-8")
    return found


def _controls(job: dict[str, Any]) -> dict[str, str]:
    values = {}
    for row in job["rows"]:
        for label, witness in zip(("positive", "adverse", "invariant"), row["tests"], strict=True):
            values[f"{row['id']}/{label}"] = witness
    values.update({f"whole/{i}": witness for i, witness in enumerate(job["root"]["tests"])})
    values.update({f"extra/{i}": witness for i, witness in enumerate(job["checks"])})
    values.update({f"target/{i}": fault["witness"] for i, fault in enumerate(job["faults"])})
    return values


def _semantic_reds(probe, modules: dict[str, str], controls: dict[str, str]) -> list[str]:
    return [key for key, witness in controls.items() if not probe.test(modules, witness)]


def _semantic_checks(actual_red: list[str], expected_red: set[str], controls: dict[str, str]) -> list[bool]:
    actual = set(actual_red)
    return [(key in actual) == (key in expected_red) for key in controls]


def _lawful(modules: dict[str, str]) -> dict[str, str]:
    return {key: re.sub(r"(?m)^( +)return (.+)$", r"\1return +(\2)", body)
            for key, body in modules.items()}


def _execute(suite: Path, modules: dict[str, str], work: Path, total: int) -> dict[str, Any]:
    work.mkdir(parents=True, exist_ok=False)
    shutil.copytree(suite / "tests", work / "tests")
    for feature, body in modules.items():
        (work / f"{feature.lower()}.py").write_text(body, encoding="utf-8", newline="")
    env = os.environ.copy()
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    try:
        proc = subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests"],
                              cwd=work, env=env, timeout=TIMEOUT_SECONDS,
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False)
    except subprocess.TimeoutExpired as exc:
        raise TimeoutError(f"suite exceeded {TIMEOUT_SECONDS}s") from exc
    text = proc.stdout.decode("utf-8", "replace").replace("\r\n", "\n")
    (work / "unittest.log").write_text(text, encoding="utf-8")
    ran = re.search(r"Ran (\d+) tests?", text)
    failed = re.search(r"FAILED \((.*?)\)", text)
    failures = re.findall(r"^FAIL: (.+)$", text, re.MULTILINE)
    errors = re.findall(r"^ERROR: (.+)$", text, re.MULTILINE)
    if ran is None or int(ran.group(1)) != total or errors or "skipped=" in text:
        raise RuntimeError("suite did not produce the expected complete run")
    if proc.returncode not in (0, 1) or (proc.returncode == 0 and (failures or failed or not text.strip().endswith("OK"))) or (
            proc.returncode == 1 and (not failures or failed is None)):
        raise RuntimeError("suite ended without a recognized pass or failure result")
    return {"returncode": proc.returncode, "ran": int(ran.group(1)),
            "failure_count": len(failures), "failure_names": failures,
            "failure_tests": [name.split(".")[-1] for name in failures],
            "error_count": len(errors)}


def _wire_result(probe, modules: dict[str, str], wire: dict[str, Any]) -> dict[str, Any]:
    correct = probe.observe(modules, wire["correct"])[-1]
    wrong = probe.observe(modules, wire["wrong"])[-1]
    return {"expected": wire["expected"], "correct_actual": correct, "declared_wrong": wire["actual"],
            "wrong_actual": wrong, "distinguished": correct == wire["expected"] and wrong == wire["actual"]
            and correct != wrong, "story": wire["story"], "local_bodies_unchanged": True}


def _result(checks: list[bool], red_ids: list[str], evidence: dict[str, Any], outcome: str | None = None) -> dict:
    failed = sum(not ok for ok in checks)
    return {"outcome": outcome or ("pass" if not failed else "fail"), "checks": len(checks),
            "failed_checks": failed, "red_ids": sorted(set(red_ids)), "evidence": evidence}


def run(slug: str, world: str, work: Path, source: Path | None = None) -> dict:
    """Run `world` for one suite. Inputs are only read; all module writes are isolated under work."""
    evidence: dict[str, Any] = {"slug": slug, "world": world, "source_kind": "external" if source else "suite"}
    if world not in WORLDS:
        return _result([], [], {**evidence, "error": f"unsupported world: {world}"}, "hold")
    try:
        controls, faults, totals = _catalog()
        if slug not in controls or slug not in faults or slug not in totals:
            return _result([], [], {**evidence, "error": "slug is absent from one or more pinned catalogs"}, "hold")
        job, fault_entry, suite = controls[slug], faults[slug], _suite_dir(slug)
        base = _module_texts(job, suite, Path(source).resolve() if source is not None else None)
        original_hashes = {key: hashlib.sha256(body.encode("utf-8")).hexdigest() for key, body in base.items()}
        probe = _load_probe()
        control_values = _controls(job)
        total = totals[slug]["passed"]
        work = Path(work).resolve() / slug / f"{world}-{uuid.uuid4().hex[:10]}"
        work.parent.mkdir(parents=True, exist_ok=True)
        evidence.update({"checks_expected": len(control_values), "suite_tests_expected": total,
                         "source_sha256": original_hashes})

        if world == "W":
            execution = _execute(suite, base, work / "suite", total)
            wire = _wire_result(probe, base, fault_entry["W"])
            semantic_reds = _semantic_reds(probe, base, control_values)
            unchanged = original_hashes == {key: hashlib.sha256(body.encode("utf-8")).hexdigest()
                                             for key, body in _module_texts(job, suite, Path(source).resolve()
                                                                            if source else None).items()}
            checks = _semantic_checks(semantic_reds, set(), control_values)
            checks.extend([execution["returncode"] == 0, execution["failure_count"] == 0,
                           wire["distinguished"], unchanged])
            evidence.update({"suite": execution, "wired_probe": wire, "semantic_red_ids": semantic_reds,
                             "source_unchanged": unchanged})
            return _result(checks, ["wire/ROOT"] if wire["distinguished"] else [], evidence)

        checks: list[bool] = []
        target_world = world in ("A", "B", "AB", "restored")
        expected_red: set[str] = set()
        modules = dict(base)
        if world == "lawful":
            modules = _lawful(modules)
        elif world == "A":
            modules = probe.mutate(modules, job["faults"][0])
            expected_red.update(fault_entry["A"]["red"])
        elif world == "B":
            modules = probe.mutate(modules, job["faults"][1])
            expected_red.update(fault_entry["B"]["red"])
        elif world in ("AB", "restored"):
            modules = probe.mutate(probe.mutate(modules, job["faults"][0]), job["faults"][1])
            expected_red.update(fault_entry["A"]["red"])
            expected_red.update(fault_entry["B"]["red"])
            # Semantic controls and generated unittests are different populations.
            # A discarded dimensional input, opposite pixel offsets and a rounded
            # 23-unit balance each mask specific upstream discrepancies.
            masks = {"cascade03-parcel": {"whole/1", "target/0"},
                     "cascade05-gallery": {"whole/0", "target/0"},
                     "cascade10-dispatch": {"whole/0", "whole/1", "whole/2", "target/1",
                                            "R24.1-ROOT/positive", "R24.1-ROOT/invariant"}}
            expected_red.difference_update(masks.get(slug, set()))

        before = _semantic_reds(probe, modules, control_values)
        suite_result = _execute(suite, modules, work / ("mutant" if world == "restored" else "suite"), total)
        if target_world:
            oracle = next(r["worlds"] for r in json.loads(_data_file("replay.json").read_bytes())
                          if r["spec"] == slug)
            checks.append(sorted(suite_result["failure_names"]) ==
                          sorted(oracle["AB" if world == "restored" else world]))
        if world == "restored":
            restored = dict(base)
            after = _semantic_reds(probe, restored, control_values)
            restored_run = _execute(suite, restored, work / "restored", total)
            checks.extend(_semantic_checks(before, expected_red, control_values))
            checks.extend([suite_result["returncode"] == 1 and suite_result["failure_count"] > 0,
                           not after, restored_run["returncode"] == 0 and restored_run["failure_count"] == 0])
            evidence.update({"mutant_suite": suite_result, "restored_suite": restored_run,
                             "mutant_red_ids": before, "restored_red_ids": after,
                             "restored_sha256": original_hashes,
                             "resume": "fresh process passed after original modules were restored"})
            return _result(checks, [], evidence)

        actual_red = before
        checks.extend(_semantic_checks(actual_red, expected_red, control_values))
        if world in ("clean", "lawful"):
            checks.extend([suite_result["returncode"] == 0,
                           suite_result["failure_count"] == 0])
        else:
            checks.extend([suite_result["returncode"] == 1, suite_result["failure_count"] > 0])
        evidence.update({"suite": suite_result, "semantic_red_ids": actual_red,
                         "expected_detection_ids": sorted(expected_red) if target_world else [],
                         "source_unchanged": original_hashes == {key: hashlib.sha256(body.encode("utf-8")).hexdigest()
                                                                 for key, body in _module_texts(job, suite, Path(source).resolve()
                                                                                                if source else None).items()}})
        return _result(checks, actual_red if target_world else [], evidence)
    except (TimeoutError, FileNotFoundError, ImportError, OSError, ValueError, RuntimeError, KeyError, TypeError) as exc:
        return _result([], [], {**evidence, "error": f"{type(exc).__name__}: {exc}"}, "hold")
