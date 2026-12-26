# Recursive Test Battery

Run one [Constellation](https://github.com/andyfunke/constellation) job in several controlled versions. Keep the tests fixed. Change one thing, then ask whether the right observer can tell the difference.

```sh
git clone https://github.com/andyfunke/recursive-test-battery.git
cd recursive-test-battery
python -B battery.py run --all --out runs/first
```

Python 3.11+ and the standard library are enough for this offline replay. Use a new output directory each time. Add `--silent` to suppress progress messages while keeping the report and timeline. The frozen run needs no model, credentials or installation of a Patron. It executes Python. Use trusted inputs and an isolated workspace.

[Ten executable specs](specs/) · [All sample documents](samples/) · [Faults and witnesses](faults.json) · [Execution evidence](evidence/) · [Campaign plan](CAMPAIGN.md) · [Adapter contract](ADAPTER.md)

## What passed

| Exercise | Evidence | What it establishes |
|---|---|---|
| Mechanical generation | [10 builds](evidence/regeneration.json) · [168 subprocesses](evidence/mechanical.jsonl) | The pinned Linux components produced and passed 915 tests, including 122 ROOT tests. 126 TestGen steps, 32 CodeGen emissions and 10 test processes exited successfully. |
| Native adapter pilot | [56 results](evidence/pilot.json) · [events](evidence/pilot.jsonl) | Six synthetic receipt controls and 50 requested native component replays passed using a second fresh build. |
| Frozen replay | [70 results](evidence/worlds.json) · [timings](evidence/local.json) | All ten subjects passed clean, lawful, A, B, wrong wiring, paired faults and restoration checks. |
| Parking | [Four trials](evidence/parking.json) | A one-cent cap fault was caught. A repair fixing the cap but raising the block price was caught by previously green neighbors. Restoring the original code passed. |
| Receipt integrity | [Portable fixture](evidence/flight.json) · [historical checks](flight-check.json) | One valid stream survived and five distinct corruptions were rejected. The included four-record stream is synthetic. |
| Historical Horus audit | [Counts only](evidence/archive-counts.json) | 1,148 invocation records include 463 rule dispositions, 598 mechanical calls and 87 worker-mode calls. 81 worker calls returned successfully. Six failed. Consumption and historical token bills remain unknown. |

The full [1,494-ticket queue](queue.csv) is a plan. Replaying a local component cannot certify a complete factory installation, a live agent, recovery after a real interruption or a graphical recipient. The [eight Postmark orders](postmark/work-orders.json) need a compatible host and independent observations. [Historical Postmark observations](postmark/history.md) are separate.

## Find the hole first

**If a recipient is required to distinguish two permissible worlds that its available information and state cannot distinguish, the architecture is missing a consequential distinction.**

The Dispatch Board starts at 24 units. Send four or five and both compact displays read 50 pixels. Send three more. The correct next widths are now 50 and 40. A renderer given just the previous width and the next shipment cannot choose correctly. Preserve a stock distinction across that handoff.

```sh
python -B distinguish.py
python -B negative.py
python -B battery.py run --spec cascade10-dispatch --world AB --out runs/pair
python -B parking.py runs/parking
python -B battery.py campaign --out runs/receipts
```

[Daedalus](DAEDALUS.md) searches for those collisions. It checks subsets of available fields against 186 conflicting pairs and three lawful controls. Stock, next shipment and scale suffice on this finite set. The same logic distinguishes measured zero from missing usage and returned output from observed consumption.

In the paired run the wrapper first visits clean, A and B once each. It compares the combined result with both singles. Six generated Ticket Window failures only appear together. Two Dispatch Board failures disappear together. See `generated_emerging` and `generated_masked` in [the results](evidence/worlds.json). The separate `emerging` and `masked` fields refer to specification witnesses.

## Choose the boundary

- **Replay** with `battery.py run`. [Local controls](LOCAL.md) execute frozen tests and fresh semantic probes. Use `--jobs 1` for serial replay or up to four concurrent subjects. Use `--source PATH` with one spec to test a trusted compatible emission. The text mutations require the original target expressions.
- **Regenerate** on Linux with Git and `python fetch_pins.py`, then `python qualify.py runs/build`. This downloads exact source revisions and verifies all 123 files against the [mechanical lock](constellation-lock.json) before qualification. The pinned TestGen enclosure requires POSIX fork. Seven long compositions also need the independent complete-expression checks in [probe.py](probe.py).
- **Dispatch** with the [scheduler](campaign.py) and an [adapter](ADAPTER.md). Every worker gets its own directory. The scheduler orders prerequisites and blocks later waves after unresolved results.
- **Audit** with `python battery.py audit fixtures/relay --out runs/audit` or substitute a real [Horus archive](HORUS.md). Use `python battery.py report evidence/mechanical.jsonl --out runs/usage` to summarize operation events.
- **Test the wrapper** with `python -B -m unittest discover -s . -p "test_*.py"`. The optional private historical archive test skips when the archive is absent.

## Read a run

Open `summary.json` for totals, `targets.csv` for actor × operation × target, `jobs.json` for verdicts and interactions, `events.jsonl` for individual receipts and `timeline.jsonl` for orchestration timestamps. A successful corruption test means the expected defect was observed. A successful worker return alone leaves acceptance and consumption open.

Wall time is measured separately from summed operation time, which can overlap. The frozen runner counts one mechanical operation per executed world. The regeneration ledger counts subprocesses. Neither count measures model calls. Repeated usage IDs count once and conflicting totals are rejected. Missing usage leaves the total unknown. Provider-reported tokens are the only model usage evidence accepted.

## Reproduce the inputs

[Sample provenance](samples/content-manifest.json) includes original digests. [Originals](samples/originals/) preserves the two files that also have normalized working copies. The remaining source samples are byte copies. [Controls](controls.json), [individual witness sets](observations.json), [generated failure names](replay.json) and [subject pins](registry.json) keep input identity separate from results. Use the deck authoring scripts only in a scratch checkout since they rewrite fixtures.
