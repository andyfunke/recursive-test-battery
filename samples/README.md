# Public sample specifications

These are self-contained sample specifications for recursive Testgen work. They keep their original rule and row structures. The three Prime-level documents remain full specifications, not summaries. The [originals](originals/) directory preserves the two byte-exact source documents that also have normalized working copies. Verify them against source_sha256 in the manifest. Postmark’s scanner marker is fictitious.

## Included

- [Postmark uberspec](postmark-uberspec.md): full draft 0.1, 27 named epochs, 12 frames, and its repeat control and rubric.
- [IDE Prime uberspec](ide-prime-uberspec.md): full collaborative IDE draft 0.2.
- [RHA Prime uberspec](rha-prime-uberspec.md): full RHA Prime 7.3 specification.
- [Parking fee demo](parking.md): two features plus a root join, with executable positive/adverse/invariant rows.
- [Ride card, version 2](ride-card.md): stateful fares, top-up, ride, refund, reset, ordering, and root-join rows.
- [Cascade sample specifications](cascade/): ten explicitly identified synthetic product specs from the local Recursive Test Battery (`cascade01` through `cascade10`). They are included as focused samples, not personal documents.

## Content audit

The source scans looked for email-shaped strings, common credential/token formats, Windows user paths, Unix home paths, and personal names/attribution. The included Postmark email strings are explicitly synthetic `.test` fixture addresses; its one credential-like `s3cret-marker` is a deliberately fake sentinel used to verify that secrets do not appear in logs or the data directory. The copy renames that sentinel to `public-test-secret-marker` without changing the test's purpose. The RHA Prime external GitHub repository URLs and pinned revisions are public source references retained as specification authority. No real credential, personal email address, phone number, or machine-user path was found in the included specs.

Two source-only wording changes are recorded here:

1. Postmark: `s3cret-marker` → `public-test-secret-marker` (synthetic test value only).
2. Ride Card: removed the attribution “Settled by Claude, not by the owner”; the line now says “Open precedence questions” and retains the same listed unresolved rule IDs and behavior questions.

All other copied files are byte-identical to their named source at preparation time. The Ride Card’s explicit open precedence questions and all other unresolved distinctions remain open; this sample does not settle them. Refer to [the content manifest](content-manifest.json) for source/copy digests and audit counts.

## Release metadata

No license grant is asserted by this sample folder. Attach the intended project license and attribution policy when assembling a public distribution. The Postmark, IDE Prime, and RHA Prime documents remain drafts/authority samples as labeled in their text.
