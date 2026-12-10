# mail-conformance

Public, client-agnostic test cases, synthetic email fixtures, and interaction invariants for desktop email clients — maintained by [Tirion](https://tirion.tools) and executed continuously against [Graphein](https://tirion.tools/graphein).

## Why this repository is public

Email clients handle untrusted input over decades-old protocols and sit in front of people's most sensitive accounts. Publishing our test cases lets users, security researchers, and other mail-client authors inspect exactly what we verify — and contribute new edge cases, malformed MIME specimens, phishing false-positive regressions, and UI invariants.

Every fixture in this repository is **100% synthetic and harmless**: no personal addresses, no real user correspondence, no tracking tokens, and no live malware or active exploit payloads.

## Layout

| Path | Contents |
| --- | --- |
| `corpus/phishing/cases.json` | Synthetic phishing detection & false-positive regression cases (brand spoofing, IDN/homograph, link-text mismatch, `&zwnj;` invisible text, social-footer HTML links, remote-tool vendor self-mail, ARC sealing, link gating) |
| `corpus/threading/cases.json` | Conversation threading & grouping cases (`References:` / `In-Reply-To:`, `Re:` fallback, non-merging repeated same-sender notifications, cross-account isolation) |
| `corpus/mime/cases.json` & `corpus/mime/eml/` | Malformed MIME, header-smuggling, RFC 2047 encoding, `List-Unsubscribe` / RFC 8058 one-click, and bidi/control-character fixtures |
| `specs/ui-invariants.json` & `specs/ui-invariants.md` | Real-pointer, wheel-scroll, context-menu, link/unsubscribe gating, sync-status transparency, and WCAG 2.1 AA / AT-SPI UI invariants |
| `specs/imap-sync.json` & `specs/imap-sync.md` | IMAP/SMTP sync, transient error retry, offline journal replay interleaving, `UIDVALIDITY`, and Gmail namespace normalization scenarios |
| `tools/validate.py` | Zero-dependency schema, ID uniqueness, and privacy/safety validator run on every PR |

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
