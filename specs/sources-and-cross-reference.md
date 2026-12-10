# External Open-Source Mail Test Suite Cross-Reference

`graphein-tests` tracks high-value, client-agnostic mail scenarios informed by mature open-source mail clients and libraries (all fixtures written clean-room as synthetic, harmless inputs — no copied GPL code or real user mail):

| Upstream Project | Reference Area | Covered in `graphein-tests` |
| --- | --- | --- |
| **Thunderbird** (`comm-central`) | `mail/base/test/browser/browser_mailContext.js`, `browser_threadTree.js`, `browser_messageHeader.js`, `browser_quickFilterBar.js`, `mailnews/mime/test/unit/`, `mailnews/imap/test/unit/`, `mailnews/db/msgdb/test/unit/test_threading.js` | `MIME-001`–`010`, `THREAD-001`–`008`, `UI-001`–`015`, `SYNC-001`–`008` |
| **Roundcube** (`roundcubemail`) | `tests/Framework/WashtmlTest.php` (HTML/CSS/SVG/mXSS sanitizer bypasses), `tests/Actions/` | `HTML-001`–`008`, `HTML-012`, `HTML-016` |
| **MimeKit** (`jstedfast/MimeKit`) | `UnitTests/TestData/` (RFC 2047, RFC 2231, nested `message/rfc822`, TNEF, multipart/related, DKIM/ARC) | `MIME-002`–`010`, `PHISH-001`–`012` |
| **Delta Chat** (`deltachat-core-rust`) | `tests/` (EFAIL direct exfiltration, unauthenticated CBC, signature-wrapping / MIME injection) | `HTML-013`, `SEC-001`, `SEC-002` |
| **K-9 Mail / Thunderbird Android** | `mail/protocols/imap/src/test/` (OAuth2, IMAP retry/reconnect, folded headers, HTML rewriting) | `SYNC-001`–`008`, `SEC-010`, `MIME-005` |
| **Geary** (`GNOME/geary`) | `test/engine/` (Gmail folder/label mapping, conversation monitoring, link spoofing) | `SYNC-004`, `SYNC-008`, `THREAD-001`–`008`, `HTML-014` |
| **NeoMutt & Dovecot** | `test/`, `src/lib-mail/` (RFC 5322 headers, duplicate header smuggling, charset/encoding torture) | `MIME-001`, `MIME-005`, `MIME-007` |
| **Graphein Red-Team & Audits** | Pre-beta red-team, Release-1 attack-surface, Windows red-team, performance complexity & WCAG 2.1 AA audits | `SEC-001`–`018`, `PERF-001`–`008`, `A11Y-001`–`010` |
