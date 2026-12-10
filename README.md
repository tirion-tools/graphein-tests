# graphein-tests

Public, client-agnostic test corpus, synthetic email fixtures, security red-team specs, performance invariants, accessibility/UI invariants, and the complete machine-verified test catalog for [Graphein](https://tirion.tools/graphein) — maintained by [Tirion](https://tirion.tools).

## Why this repository is public

Email clients parse untrusted bytes over decades-old protocols and sit in front of people's most sensitive accounts. Publishing **every test suite and invariant we run** lets users, security researchers, and other mail-client authors inspect exactly what Graphein is verified against — and contribute new edge cases, XSS/MIME specimens, phishing false-positive regressions, and UI invariants.

Every fixture in this repository is **100% synthetic and harmless**: no personal addresses, no real user correspondence, no tracking tokens, and no live malware or active exploit payloads.

## Complete Test Inventory (`1,990` tests)

Every commit in Graphein's repository runs `python3 tools/test_parity.py --verify` (via `workflow-lint.sh`, `land.sh`, and CTest `test_parity`) to prove **1-to-1 parity** against this repository:

- **Total tests verified:** `1,990` (see [catalog/SUMMARY.md](catalog/SUMMARY.md) for all 380+ suites and [catalog/tests.json](catalog/tests.json) for every individual test ID)
- **Catalog SHA-256 (`catalog_sha256`):** `c41c71e38bc6c6c8b752b664de4619806c67de820f439561533b19a74b7fd084`
- **Manifest SHA-256 (`MANIFEST.sha256`):** `a6fed6668f0c97921799e66dc6a678dae77b738b4819a8b4d9ef510472939787`

### Breakdown by layer

| Layer | Tests | What it verifies |
| --- | ---: | --- |
| `cpp-unit` | 827 | Desktop C++ core: phishing scorer & feeds, `MessageSignals` T17 decoder, DB queries, OAuth2/PKCE, `mailto:` parsing, account setup, certificate pinning, key management, protection chips, rules, calendar, contacts, attachments, sandbox/platform mitigations |
| `csharp-unit` | 593 | Mail engine (.NET NativeAOT): IMAP/SMTP sync, offline journal & transient-error retry, MIME/TNEF/MBOX/CalDAV/JMAP/Sieve parsers, DKIM/SPF/DMARC/ARC signal extraction, RFC 8058 unsubscribe, conversation threading, S/MIME & OpenPGP policy |
| `rust-unit` | 157 | Sandboxed Rust helpers: HTML sanitizer (`graphein-sanitizer`), document/archive scanner (`graphein-docscan`), image previewer (`graphein-previewer`), remote image fetcher (`graphein-fetcher`), full-text search indexer (`graphein-indexer`), PGP/crypto helper (`graphein-crypto`), Landlock/seccomp confinement |
| `conformance` | 161 | Portable, client-agnostic JSON/EML conformance corpus & invariants (detailed below) |
| `cpp-integration` | 140 | Composer model, MIME assembly, address/reply/template/spelling checks, send checks, PDF/print rasterization & portal handoff, search indexer contract, CEF renderer channel |
| `gui-xvfb` | 53 | Live desktop binary driven with real X11 pointer/wheel/keyboard events (`xdotool`) and screen-reader tree verification (`AT-SPI2`) under headless `Xvfb` (plus Wayland/KWin `fcitx5` input test) |
| `fuzz` | 42 | Coverage-guided `libFuzzer` (C/C++), `SharpFuzz` (C#), and `cargo-fuzz` (Rust) harnesses over IPC envelopes, `MessageSignals`, MIME, TNEF, MBOX, S/MIME, Sieve, CalDAV, JMAP, `mailto:`, OAuth, and sanitizer manifests |
| `cpp-e2e` | 16 | Full sandboxed end-to-end runs against local IMAP/SMTP servers: sync acceptance, send flow, certificate exceptions, sandbox denial matrix, search pipeline |
| `integration-e2e` | 1 | Live Dovecot ManageSieve rule-watch end-to-end verification |
| **Total** | **1,990** | |

## Portable Conformance Suites (`161` cases + `24` raw fixtures)

| Suite | Path | Cases | Coverage |
| --- | --- | ---: | --- |
| **Phishing & False Positives** | [corpus/phishing/cases.json](corpus/phishing/cases.json) | 12 | `L1` link-text mismatch Danger, `C3` HTML-only links (popular social-footer exclusion vs shady domains), `C2.invisible` `&zwnj;` (verified same-domain vs unverified attack), `F2` remote-tool vendor self-mail vs tech-support scam, real-world brand regressions (Amex `go.amex`, Amazon, Canada Post, Sentry, Alectra, Wayfair), lookalike spoofing |
| **HTML & CSS Sanitizer** | [corpus/html-sanitizer/cases.json](corpus/html-sanitizer/cases.json) | 21 | Script & inline event XSS, `javascript:`/`vbscript:`/`data:text/html`, `<base>`/`<meta refresh>`/`<form>`/`formaction`, CSS `url()`/`@import`/`@font-face`/unicode-escaped `\75\72\6c`/protocol-relative tracking, `srcset`/`<picture>`/`<video poster>`/`<table background>`/`<link preload>` bypasses (Roundcube `WashtmlTest` + SnappyMail), SVG/MathML/`<template>`/mXSS, `file://`/`smb://`/UNC NTLM leak blocking, remote GIF blocking, EFAIL dangling-tag isolation, link-manifest capture |
| **Red-Team & Security** | [corpus/redteam-security/cases.json](corpus/redteam-security/cases.json) | 23 | EFAIL / unauthenticated OpenPGP CBC, signature-wrapping & clearsign wrapper spoofing, RLO `U+202E` spoofed executables (`A5`), encrypted archives, zip-slip & zip-bomb bounds, QR-code phishing (`L11`), device-code lures (`L10`), Cyrillic IDN homographs (`P5`), display-name spoofing (`P3`), DKIM `l=` & SPF 10-lookup limits, extreme iCal `RRULE` bounds, MBOX `>From ` integrity, OAuth2 PKCE/state/loopback, `mailto:` CRLF & `attach=` rejection, TLS pinning before `NeedSecret`, portal-only external open, Landlock + seccomp sandbox, T17 decoder bounds, `--profile` refusal, Family Safety zero-content alerts, RFC 8058 DKIM gating |
| **MIME & Header Torture** | [corpus/mime/cases.json](corpus/mime/cases.json) & [corpus/mime/eml/](corpus/mime/eml/) | 17 | 17 raw `.eml` specimens: duplicate `From:` and `Content-Type:` smuggling, RFC 8058 `List-Unsubscribe` + one-click, 3-level nested `message/rfc822`, RFC 2046 `multipart/digest` expansion without HTML hijack, mixed ISO-8859-1/UTF-8 RFC 2047 & §6.2 adjacent-word whitespace, RFC 2231 multi-section attachment filenames, RFC 5322 group syntax + header comments, 60-level nested multipart bomb, DKIM `l=` + double `From:`, OpenPGP clearsign wrapper, extreme iCal `RRULE`, Unicode RLO `U+202E` headers, HTML-only script/unclosed tags, deep `multipart/mixed → related → alternative` |
| **Conversation Threading** | [corpus/threading/cases.json](corpus/threading/cases.json) | 8 | Strict `In-Reply-To`/`References` chains, non-merging repeated automated notifications (`Your balance update`), `Re:` fallback within 30-day window, cross-account isolation, out-of-order delivery, nested `RE: Fwd: Re:` normalization, missing-root sibling grouping |
| **Composer Markup & Keyboard** | [specs/composer-editing.json](specs/composer-editing.json) | 28 | Every composer formatting option (`B`/`I`/`U`/`S`, 4 font families, 6 font sizes, 8 text colours, 5 highlights, 4 alignments, bullet/numbered lists, indent/outdent/quote, links & unsafe URL rejection, inline PNG images, signatures, Clear formatting, Rich↔Plain text), touch-typing editing/selection (`Shift+Home`/`Shift+End`, word jumps/selection, mouse drag-select, `Ctrl+Z`/`Y`/`Shift+Z` without re-clicking body, Squire shortcuts `Ctrl+D`/`Shift+5/6/7/8/9`), Wayland `text-input-v3` empty-preedit guard, full `Tab`/`Shift+Tab` focus cycle, recipient chips, Light/Dark chrome outline checks, and inline reply flow |
| **UI & Pointer Invariants** | [specs/ui-invariants.json](specs/ui-invariants.json) | 22 | Full-row right-click (20%/50%/90% over hover actions), one-click right-click switch while another menu is open, popup hover isolation, header copy icon visibility during right-click menu, verified headerless newsletter body-link Unsubscribe fallback, configurable Responsive/Manual folder-open selection (Junk always empty), conversation-card scroll isolation (with body positive control), continuous wheel scroll past 64-row chunk boundaries, Unsubscribe `"Open in browser…"` link gating, multi-select (`Shift+Arrows`/`PgUp`/`PgDown`/`Home`/`End`, `Ctrl+A` across all unpaged folder/unified messages including directly from Folders), search-result section-stable selection across Top hits & refresh, `Tab` skipping splitters while `F6` retains WCAG 2.1.1 splitter focus, `Ctrl+F` search & restore, bidi RLO stripping, sync-failed Operations visibility & recovery, inline layout & background-worker responsiveness |
| **IMAP & Sync Quirks** | [specs/imap-sync.json](specs/imap-sync.json) | 12 | Transient IMAP `NO` retry (`System Error (Failure)`, `[UNAVAILABLE]`, `[SERVERBUG]`), mid-sync offline journal interleaving, automatic backoff recovery clearing `Sync failed`, Gmail `[Gmail]/` prefix stripping & special-use mapping, 7-day historical backfill guard, `UIDVALIDITY` reset, server `EXPUNGE` race, IMAP modified UTF-7 folders, malformed `BODYSTRUCTURE`, JMAP `cannotCalculateChanges` & partial `Email/set` recovery |
| **Performance Invariants** | [specs/performance-invariants.json](specs/performance-invariants.json) | 8 | Zero unindexed SQLite FK delete `SCAN`s, migration-vs-schema index parity, hot-query `EXPLAIN QUERY PLAN` guard (zero `SCAN` / `TEMP B-TREE`), zero serial fsync/scrub/prune loops in mail engine, zero N+1 DB or `O(G^2)` loops in desktop, background worker lane isolation, `ImGuiHoveredFlags_NoPopupHierarchy`, wrapped `TextRun` inline width guard |
| **Accessibility (WCAG 2.1 AA)** | [specs/accessibility-invariants.json](specs/accessibility-invariants.json) | 10 | AT-SPI2 tree completeness, WCAG 2.5.8 24×24 px targets at 100% & 200%, 100%/125%/200% text reflow without pane drift, pointer vs keyboard focus-visible rings, 20-dialog modal focus traps & opener restoration, spoof-safe header copy to X11 `CLIPBOARD`, mouse Back button (button 8), grade-5 plain-language string lint, X11/Wayland `fcitx5` early input, clicking dialog buttons while text inputs hold focus |
| **Reader HTML Canaries** | [corpus/reader-fixtures/](corpus/reader-fixtures/) | 7 files | Byte-for-byte mirror of Graphein's synthetic renderer CSP & security canaries (`js-canary.html`, `p4-data-image.html`, `p5-fonts-media.html`, `link-focus.html`, `long-scroll.html`, `reader-features.html`, `resources.html`) |

See [specs/sources-and-cross-reference.md](specs/sources-and-cross-reference.md) for the upstream mapping to Thunderbird (`comm-central`), Roundcube (`WashtmlTest`), SnappyMail, Evolution, Trojitá, Claws Mail, MimeKit, Stalwart/Fastmail JMAP, Delta Chat, Sequoia/OpenPGP-interop, Rspamd/DMARC-interop, K-9 Mail, Geary, NeoMutt, Dovecot, and libical/sabre.

## Verifying locally

Verify schema integrity, privacy/synthetic-domain hygiene, `catalog_sha256`, and byte-for-byte `MANIFEST.sha256` hashes:

```bash
python3 tools/validate.py
sha256sum -c MANIFEST.sha256
```

To verify that a Graphein build's tests match this repository 1-to-1, compare `manifest_sha256` and `catalog_sha256` printed by Graphein's CI (`tools/test_parity.py --verify` / `tests/conformance/SOURCE.txt`) against:

```bash
sha256sum MANIFEST.sha256
```

## Contributing a test case

1. Add a synthetic entry to the relevant `corpus/*.json` or `specs/*.json` file (and `.eml` under `corpus/mime/eml/` if needed).
2. Use RFC 2606 reserved domains (`.example`, `example.com`, `example.org`, `example.net`) for synthetic senders/targets; public brand domains are allowed only in explicit brand-regression or false-positive fixtures with synthetic local-parts (`noreply@`, `billing@`, `alerts@`) and synthetic URLs with no real user tokens.
3. Run `python3 tools/validate.py` and verify it exits `0`.

## License

MIT — see [LICENSE](LICENSE).
