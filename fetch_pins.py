"""Materialize the exact local Constellation pins into runs/package without dispatch.py."""
from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import os
import re
import subprocess
from pathlib import Path


BATTERY = Path(__file__).resolve().parent
ROOT = BATTERY
LOCK = BATTERY / "constellation-lock.json"
PACKAGE = ROOT / "runs" / "package"
SOURCES = ROOT / "runs" / "sources"


def lock_entries() -> list[dict]:
    data = json.loads(LOCK.read_text(encoding="utf-8"))
    entries = []
    for module_name, module in data["skills"].items():
        for entry_name, file in module["files"].items():
            entries.append({"module": module_name, "name": entry_name,
                            "repo": file.get("repo", module["repo"]),
                            "commit": file.get("commit", module["commit"]), **file})
    return entries


def verify(package: Path = PACKAGE) -> dict:
    package = Path(package).resolve()
    checked, missing, mismatched = 0, [], []
    for entry in lock_entries():
        destination = (package / entry["path"]).resolve()
        if not destination.is_relative_to(package):
            raise ValueError(f"locked path escapes package: {entry['path']}")
        if not destination.is_file():
            missing.append(entry["path"])
            continue
        digest = hashlib.sha256(destination.read_bytes()).hexdigest()
        checked += 1
        if digest != entry["sha256"]:
            mismatched.append({"path": entry["path"], "expected": entry["sha256"], "actual": digest})
    return {"package": str(package), "expected_files": len(lock_entries()), "checked_files": checked,
            "missing": missing, "mismatched": mismatched, "verified": not missing and not mismatched}


def _git(repo_dir: Path, *args: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(repo_dir), *args], timeout=90,
                                   env={**os.environ, "GIT_TERMINAL_PROMPT": "0"})


def materialize(package: Path = PACKAGE) -> dict:
    package = Path(package).resolve()
    entries = lock_entries()
    groups: dict[tuple[str, str], list[dict]] = {}
    for entry in entries:
        groups.setdefault((entry["repo"], entry["commit"]), []).append(entry)

    def fetch(group):
        repo, commit = group
        if not re.fullmatch(r"andyfunke/[A-Za-z0-9-]+", repo) or not re.fullmatch(r"[a-f0-9]{40}", commit):
            raise ValueError(f"invalid pinned repository or commit: {repo} {commit}")
        checkout = SOURCES / commit
        checkout.mkdir(parents=True, exist_ok=True)
        if not (checkout / ".git").exists():
            subprocess.run(["git", "-C", str(checkout), "init", "-q"], check=True, timeout=20)
        fetch_head = checkout / ".git" / "FETCH_HEAD"
        if not fetch_head.exists() or commit not in fetch_head.read_text(encoding="utf-8", errors="replace"):
            _git(checkout, "fetch", "-q", "--depth=1", f"https://github.com/{repo}.git", commit)
        for entry in groups[group]:
            raw = _git(checkout, "show", f"{commit}:{entry['repository_path']}")
            if hashlib.sha256(raw).hexdigest() != entry["sha256"]:
                raise ValueError(f"source hash mismatch: {repo}@{commit}:{entry['repository_path']}")
            destination = (package / entry["path"]).resolve()
            if not destination.is_relative_to(package):
                raise ValueError(f"locked path escapes package: {entry['path']}")
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(raw)
        return {"repo": repo, "commit": commit, "files": len(groups[group])}

    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
        fetched = list(pool.map(fetch, groups))
    result = verify(package)
    result["repositories"] = fetched
    if not result["verified"]:
        raise ValueError(json.dumps(result, ensure_ascii=False))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package", type=Path, default=PACKAGE)
    parser.add_argument("--verify-only", action="store_true", help="check the local package without fetching")
    args = parser.parse_args()
    result = verify(args.package) if args.verify_only else materialize(args.package)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    raise SystemExit(0 if result["verified"] else 1)
