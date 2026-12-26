# Historical Postmark observations

These records are included to show why the proposed work orders exist. They are scoped to two local candidate revisions and do not constitute full product acceptance.

## Candidate `6498f0cb8a0a`

An independent browser examiner selected the seeded Ana/Bo conversation. The indented `Re: Plan` child was visible as a control, but clicking it did not show Bo's sender/date/body. A separate fake-server snapshot showed UID 2 changing from unseen to Seen after the click. The examiner recorded this as a bounded contradiction for the two-message RB-20 observation and retained screenshots plus a browser script.

## Candidate `392e9d7c9bc5`

A later bounded independent recheck rendered the same seeded child after expansion; collapse hid its body and re-expansion restored it. The server snapshot showed UID 2 unseen before expansion and Seen after it rendered. The recheck passed this two-message interaction, but the five-message/two-branch RB-20 fixture and other rubric challenges were not run. The report therefore kept all 27 rubric rows open.

The historical failure and recheck are not receipts for the work orders in this folder. Each proposed order still requires an isolated integration run with its stated independent witnesses.
