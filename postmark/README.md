# Postmark host work orders

This folder carries eight structured proposed host work orders in [work-orders.json](work-orders.json). Each order has an ID, frozen-spec requirement references, a control, a fault injection, expected results, and independent witnesses. Each is marked `proposed` and `integration_required: true`.

The work orders use the full sanitized source copy at [samples/postmark-uberspec.md](../samples/postmark-uberspec.md). Earlier local observations are summarized in [history.md](history.md); they are evidence about prior candidate revisions, not receipts for these proposed orders. No run, model launch, public upload, or product acceptance is asserted here.

Before a host can execute the orders, it needs an isolated candidate install, resettable fake mail and OAuth hosts, examiner-owned fixtures and expected results frozen before candidate disclosure, deterministic fault barriers, independent browser/request capture, and retained fake-server snapshots/submission records. A missing integration point leaves the affected work order open.
