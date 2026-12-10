# External Open-Source Mail Test Suite Cross-Reference

`graphein-tests` tracks high-value, client-agnostic mail scenarios informed by mature open-source mail clients, libraries, and security research suites (all fixtures written clean-room as synthetic, harmless inputs — no copied GPL code or real user mail):

| Upstream Project | Reference Area | Covered in `graphein-tests` |
| --- | --- | --- |
| **Thunderbird** (`comm-central`) | `mail/base/test/browser/browser_mailContext.js`, `browser_threadTree.js`, `browser_messageHeader.js`, `browser_quickFilterBar.js`, `mailnews/mime/test/unit/`, `mailnews/imap/test/unit/`, `mailnews/db/msgdb/test/unit/test_threading.js`, `calendar/test/` | `MIME-001`–`010`, `MIME-016`, `THREAD-001`–`008`, `UI-001`–`015`, `SYNC-001`–`008`, `SEC-022` |
| **Roundcube** (`roundcubemail`) | `tests/Framework/WashtmlTest.php` (HTML/CSS/SVG/mXSS/`formaction` sanitizer bypasses), `tests/Actions/` | `HTML-001`–`008`, `HTML-012`, `HTML-016`–`019`, `HTML-021` |
| **SnappyMail** (`the-djmaze/snappymail`) | HTML sanitizer tracking-pixel bypasses (`srcset`, `<picture>`, `<video poster>`, `<table background>`, CSS unicode escapes, `<link rel=preload>`) | `HTML-017`–`020` |
| **Evolution** (`evolution-data-server`) | `tests/libcamel/` (RFC 2047 §6.2 whitespace rules, 60-level nested MIME bombs, IMAP modified UTF-7) | `MIME-011`, `MIME-013`, `SYNC-009` |
| **Trojitá & Claws Mail** (`KDE/trojita`, `claws-mail`) | `tests/Imap/` (`BODYSTRUCTURE` NIL/zero-byte quirks, mbox `>From ` escaping) | `SYNC-010`, `SEC-023` |
| **MimeKit** (`jstedfast/MimeKit`) | `UnitTests/TestData/` (RFC 2047, RFC 2231, nested `message/rfc822`, deep multipart bombs, TNEF, DKIM/ARC) | `MIME-002`–`010`, `MIME-013`, `PHISH-001`–`012` |
| **Stalwart & Fastmail JMAP** (`stalwartlabs/mail-parser`, `jmap-client`) | RFC 5322 group syntax & comments, JMAP `cannotCalculateChanges` & partial `Email/set` failures | `MIME-012`, `SYNC-011`, `SYNC-012` |
| **Delta Chat & Sequoia / OpenPGP-interop** | EFAIL direct exfiltration, unauthenticated CBC, signature-wrapping, clearsign wrapper spoofing | `HTML-013`, `MIME-015`, `SEC-001`, `SEC-002`, `SEC-021` |
| **Rspamd & DMARC/DKIM-interop** | DKIM `l=` body-length abuse, duplicate `From:` smuggling, SPF 10-lookup recursion limit | `MIME-014`, `SEC-019`, `SEC-020` |
| **K-9 Mail & Geary** | OAuth2/PKCE, IMAP retry/reconnect, Gmail folder/label mapping, conversation monitoring, link spoofing | `SYNC-001`–`008`, `SEC-010`, `HTML-014` |
| **NeoMutt, Dovecot, libical & sabre/vobject** | RFC 5322 headers, duplicate header smuggling, charset torture, extreme `RRULE` & unknown `VTIMEZONE` bounds | `MIME-001`, `MIME-005`, `MIME-007`, `MIME-012`, `MIME-016`, `SEC-022` |
| **Graphein Red-Team & Audits** | Pre-beta red-team, Release-1 attack-surface, Windows red-team, performance complexity & WCAG 2.1 AA audits | `SEC-001`–`023`, `PERF-001`–`008`, `A11Y-001`–`010` |
