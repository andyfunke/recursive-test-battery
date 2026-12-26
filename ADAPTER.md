# Run the queue

Start in a Linux clone with Python 3.11+ and Git. The included adapter checks the freshly generated component bytes against the frozen deck before replaying the requested mutation. Only use a trusted local build.

```sh
python fetch_pins.py
python qualify.py runs/build
export REGENERATED="$PWD/runs/build"
python battery.py campaign --through 2 --adapter native.py --out runs/pilot
```

Wave 0 always exercises six controls on the supplied Relay fixture. The portable default substitutes a synthetic tape for the private archive and therefore establishes fixture behavior only. Use `--relay PATH` for a compatible original archive. Waves 1 and 2 request 50 serial component trials. The native adapter does not implement later waves. A missing adapter produces holds when an adapter is required. Never point this command at an untrusted executable.

## Substitute a host

Pass a Python file via `--adapter PATH`. The scheduler starts a fresh process with the absolute request.json path as its sole argument. Its working directory is a unique attempt directory. Read the request for `root`, `subject`, `ticket`, `world`, `wave`, `route`, `schedule`, `repeat`, `requires`, `dependencies`, `witness`, `attempt` and `previous`. The status copied from the queue is planning metadata. Dependency directory names are relative to the attempt directory's parent.

1. Resolve the pinned subject, freeze the candidate and select the actual requested route. Hold any unsupported route. Preserve the untouched controls. Inject only the requested change into a working copy. Run the real recipient and its independent oracle.
2. Append one JSON object per invocation to `events.jsonl`. Emit progress when there is evidence. Write a final `result.json` and exit zero for a completed adjudication, including a detected failure. A process error is an infrastructure hold.
3. Keep observation files alongside the result. The adapter is trusted to verify their meaning. The scheduler checks identity, schema, attribution and the indicated receipt. It cannot prove that an arbitrary external observer is honest.

An illustrative receipt and corresponding result follow. Replace the example identifiers and evidence with the actual job values.

```json
{"ticket":"example","event_id":"read-1","actor":"observer","operator":"read","target":"panel","kind":"mechanical","outcome":"pass","duration_ms":14,"finished":"2026-01-01T00:00:00Z","input_tokens":0,"output_tokens":0,"consumed":true}
```

```json
{"ticket":"example","subject":"example-pin","outcome":"pass","verified":true,"witness_event":"read-1","evidence":"observation.json"}
```

Event outcomes are pass, fail, hold or unknown. Kinds are mechanical, patron, rule or unknown. Use patron for a worker invocation. Record `returned`, `accepted` and `consumed` independently. A passing job needs a successful consumed event with its matching ID and verification flag. Use null for unreported usage. Use a shared `usage_id` for multiple receipts from one provider request inside a ticket. Cached input is a subset of input. The ledger preserves extra fields such as exchange IDs, model ID, sender, recipient, timestamps and causal links.

## Bound the return

A failed result may request a child with `"retry":true` and a nonempty `cause` identifying the evidenced discrepancy. The adapter owns diagnosis and any authorized patch in the new child. Keep the current oracle frozen and rerun the whole affected boundary. Each cause can reopen the parent once, up to three children. The scheduler retains all attempts and uses the last disposition. A held result cannot request a retry.

Each adapter has a 300-second wall limit and a 95-second event-file inactivity limit. File activity is a liveness signal only. The watchdog cannot judge whether two different events constitute semantic progress. Each wave waits for its prerequisite tickets. Parallel schedules use at most four concurrent attempts. Later waves hold on an unresolved earlier wave. A Postmark recheck can still inspect a failed fault attempt within the same wave. The full [campaign](CAMPAIGN.md) describes the additional independent host obligations.
