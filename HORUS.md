# Horus invocation telemetry

`horus.py` is a standard-library, offline receipt reader. Call `events(Path(folder))` to get one dictionary per recorded `R.run` invocation. It accepts either:

- a Relay25 archive folder containing `complete.json`, `receipts.json`, and the ticket `.jsonl` tapes; or
- a run folder containing `run.json` plus `receipts/records.jsonl` (an optional `receipts.json` can add dispatch metadata).

The raw record chain is checked before events are returned: canonical envelope encoding, record digest, previous-line hash, final newline, run id when present, duplicate key detection, and the Relay summary head when available. An invalid tape raises `TelemetryError`; it does not yield partial telemetry.

Each event has the requested `event_id`, `actor`, `operator`, `target`, `kind`, `outcome`, `duration_ms`, `input_tokens`, and `output_tokens` fields. Useful fields also include `ticket`, `exchange`, `recipient`, `initiator`, `raw_outcome`, `returned`, `accepted`, `mode`, `verdict`, and `timestamp_ms`. Actor is the recorded recipient for script, library, and worker invocations; other modes use the dispatch actor when present, then the recipient. `initiator` preserves the record giver separately. The operator comes from the dispatch operator or raw occurrence operator, with the exchange id as a last recorded fallback. `recipient` is the patron/target. `returned` is true only for an explicitly recorded successful return. `accepted` is a separate tri-state field and remains `None` when receipts do not record acceptance. `outcome` is `pass`, `fail`, `hold`, or `unknown`. Token values remain `None` unless exact nonnegative integer counts are present in the raw invocation record; no estimates are made.

`kind` reports `rule` when a rule is explicitly recorded, `mechanical` for library/script/shell/subprocess/command modes, and `patron` for worker/agent/patron modes. Otherwise it is `unknown`.

Run tests from the repository root:

```powershell
python -B -m unittest discover -s . -p test_horus.py -v
```

The portable fixture in `fixtures/relay` is synthetic: four small contract records in a made-up `relay251` run, one dispatch summary, and no source-run content. It makes the full reader and the existing `Cascade/flight.py` verifier runnable without access to the transferred archive. The wrapper test calls `flight.self_test()` on this fixture and expects the clean control plus all five corruption checks to complete. The optional real archive test reads the local Relay25 evidence in place and never copies its log contents.

The original Flight verifier can also be run directly against the synthetic fixture from the repository root:

```powershell
python -B flight.py verify
python -B flight.py self-test
```

Consumption is recorded only from an explicit boolean consumed field on the invocation, its ran payload or the matching dispatch. It remains unknown otherwise.

Set RELAY_ARCHIVE to an existing Relay25 directory to include the historical archive test. The Parking fixture uses the public project namespace in its provenance comments. Test bodies are unchanged.
