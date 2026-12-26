# Local candidate battery

`localrun.py` exposes `run(slug, world, work, source=None)`. It uses the root `controls.json`, `faults.json`, `q2.json`, `probe.py`, and `suites/<slug>` from this repository. `source` may name an external directory containing flat lower-case module files such as `sheets.py` and `ink.py`; the pinned suite remains the test oracle.

Supported worlds are `clean`, `lawful`, `A`, `B`, `W`, `AB`, and `restored`. Every invocation creates a unique isolated work directory below `work/<slug>/`; it copies the suite tests and writes only candidate modules there. A new Python subprocess runs the suite from a fresh process, with a 30 second timeout. The caller’s source files are read-only from this runner’s perspective. The `restored` world runs the combined mutant, restores the original module text in another isolated copy, and confirms the restored suite passes in a new process.

`outcome: pass` means the world’s expected detection or control was verified. Mutation worlds pass when their expected semantic red IDs, including their target witness, are observed and the real unittest suite fails. `W` passes when the unmodified leaf suite passes and the correct root expression matches its declared expected value while the wired alternative matches its declared wrong value. `failed_checks` counts unmet runner assertions; intentional mutation detections are returned in `red_ids` and do not count as runner failures. `hold` means the run could not complete because an input was missing, malformed, or exceeded the subprocess bound.

Example:

```python
from pathlib import Path
from localrun import run

result = run("cascade01-duplex", "A", Path("candidate-work"))
```

Run the focused runner contract tests with:

```powershell
python -m unittest discover -s . -p test_localrun.py
```

This is a local suite and wiring battery. It does not implement a host-side adjudication protocol or consume prior receipts. Revision/resume is covered only by the local `restored` world; an external receipt-aware adapter would still need to bind immutable revision IDs, resume from a prior attempt, and prove the restored module hash against that revision before reporting delivery.

## Pinned mechanical qualification

`fetch_pins.py` reads the lock stored in this repository and materializes those exact file blobs into `runs/package/` from each locked Git commit. 
On Linux, run `python fetch_pins.py`, then `python qualify.py runs/fresh`. To verify an existing package without downloading anything, use `python fetch_pins.py --verify-only`. PATRONS may point to a verified alternative package's references/patrons directory.

Each cases, inventory, write, CodeGen emission and unittest discovery subprocess receives an individual timing and zero-token record. A passing subprocess records a clean exit. The separate results.json checks the emitted state, test totals and unresolved obligations. Pinned TestGen requires POSIX fork. Native Windows can run the frozen battery and reports a hold for regeneration.
