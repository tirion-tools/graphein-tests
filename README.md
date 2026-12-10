# graphein-tests

Public, client-agnostic test corpus, synthetic email fixtures, security red-team specs, performance invariants, and accessibility/UI invariants for desktop email clients — maintained by [Tirion](https://tirion.tools) and executed continuously against [Graphein](https://tirion.tools/graphein).

## Why this repository is public

Email clients parse untrusted bytes over decades-old protocols and sit in front of people's most sensitive accounts. Publishing **every test suite and invariant we run** lets users, security researchers, and other mail-client authors inspect exactly what Graphein is verified against — and contribute new edge cases, XSS/MIME specimens, phishing false-positive regressions, and UI invariants.

Every fixture in this repository is **100% synthetic and harmless**: no personal addresses, no real user correspondence, no tracking tokens, and no live malware or active exploit payloads.

## Suites

| Path | Cases | Contents |
| --- | --- | --- |
| `corpus/phishing/cases.json` | 12 | Brand spoofing, link-text mismatch `L1`, `C3` social-footer exclusion, `&zwnj;` `C2.invisible`, remote-tool vendor `F2`, real-world false-positive regressions |
| `corpus/html-sanitizer/cases.json` | 16 | Script/event XSS, `javascript:`/`data:`, `<base>`/`<meta>`/`<form>`, CSS/SVG/mXSS bypasses (Roundcube `WashtmlTest`), `file://`/`smb://` NTLM leak blocking, remote GIF blocking, EFAIL |
| `corpus/redteam-security/cases.json` | 18 | EFAIL / unauthenticated CBC, signature wrapping, RLO `A5` spoofed executables, zip-slip/bombs, QR `L11` & device-code `L10`, OAuth PKCE/loopback, `mailto:` CLI injection, TLS pinning, portal-only open, Landlock/seccomp sandbox, Family Safety |
| `corpus/mime/cases.json` & `eml/` | 10 | Duplicate `From:`/`Content-Type:` smuggling, RFC 8058 `List-Unsubscribe` one-click, 3-level nested `message/rfc822`, mixed-charset RFC 2047, RFC 2231 filename continuations, Unicode RLO bidi overrides, deep `mixed→related→alternative` |
| `corpus/threading/cases.json` | 8 | `References:`/`In-Reply-To:`, repeated same-sender non-reply notifications not merging, out-of-order delivery, nested `RE: Fwd: Re:`, missing-root siblings, cross-account isolation |
| `specs/ui-invariants.json` | 15 | Full-row right-click, one-click menu switch, popup hover isolation, conversation-card scroll isolation, continuous virtualized wheel scroll, Unsubscribe open-in-browser, multi-select, keyboard `Shift+F10`, `Ctrl+F` search, bidi stripping |
| `specs/imap-sync.json` | 8 | Transient IMAP retry, mid-sync journal replay interleaving, backoff recovery, Gmail `[Gmail]/` & special-use mapping, 7-day backfill guard, `UIDVALIDITY`, `EXPUNGE` races |
| `specs/performance-invariants.json` | 8 | Zero unindexed SQLite FK delete scans, migration parity, hot-query plans, zero serial fsync/scrub loops, zero N+1 DB loops, background worker lanes, popup hover & wrapped-run guards |
| `specs/accessibility-invariants.json` | 10 | AT-SPI2 completeness, WCAG 2.5.8 24px targets, 100%/125%/200% reflow, focus-visible rings, 20-dialog modal focus traps, spoof-safe header copy, mouse Back, grade-5 plain language, Wayland/X11 early input |
| `corpus/reader-fixtures/` | 7 | Byte-for-byte mirror of Graphein's synthetic HTML reader acceptance & CSP canary fixtures (`js-canary.html`, `p4-data-image.html`, `p5-fonts-media.html`, etc.) |
| `catalog/tests.json` & `catalog/SUMMARY.md` | all | Complete machine-verified inventory of every C++, C#, Rust, GUI, E2E, fuzz, and conformance test executed in Graphein |
| `MANIFEST.sha256` | — | Cryptographic SHA-256 manifest of every corpus, spec, fixture, and catalog file — verified in Graphein CI by `tools/test_parity.py --verify` |
| `specs/sources-and-cross-reference.md` | — | Cross-reference to Thunderbird, Roundcube, MimeKit, Delta Chat, K-9 Mail, Geary, NeoMutt, Dovecot, and Graphein's own red-team/perf/a11y audits |

## Cryptographic 1-to-1 parity proof

Graphein's CI runs `python3 tools/test_parity.py --verify` on every commit and pull request, proving two invariants:
1. **Catalog equivalence:** The sorted set of every test case defined in Graphein (`catalog_sha256`) matches `catalog/tests.json` with zero missing and zero extra tests.
2. **Byte-for-byte fixture equivalence:** Every corpus file, spec, and reader HTML fixture matches `MANIFEST.sha256` identically, and Graphein records the exact `graphein-tests` commit SHA and `manifest_sha256` in `tests/conformance/SOURCE.txt`.

## Validating locally

```bash
python3 tools/validate.py
```

## Contributing a test case

1. Add a synthetic entry to the relevant `corpus/*.json` or `specs/*.json` file (and `.eml` under `corpus/mime/eml/` if needed).
2. Use RFC 2606 reserved domains (`.example`, `example.com`, `example.org`, `example.net`) for synthetic senders/targets; public brand domains are allowed only in explicit brand-regression or false-positive fixtures with synthetic local-parts (`noreply@`, `billing@`, `alerts@`) and synthetic URLs with no real user tokens.
3. Run `python3 tools/validate.py` and verify it exits `0`.

## License

MIT — see [LICENSE](LICENSE).
