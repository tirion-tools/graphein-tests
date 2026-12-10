# Thunderbird Scenario Cross-Reference

We track high-value email-client scenarios from Thunderbird's public test suites (`comm-central`) — focusing on protocol, MIME, threading, and real-user UI behaviors rather than Gecko/XUL internals.

## Covered in `graphein-tests`

| Area | Thunderbird reference | `graphein-tests` IDs |
| --- | --- | --- |
| Row context menu (full width, multi-select, switch while open, keyboard `Shift+F10`) | `mail/base/test/browser/browser_mailContext.js` | `UI-001`, `UI-002`, `UI-003`, `UI-011`, `UI-012` |
| Thread-tree selection, virtualized scrolling, focus after delete | `mail/base/test/browser/browser_threadTree.js` | `UI-005`, `UI-007`, `UI-015` |
| Header actions, unsubscribe link gating, bidi spoofing protection | `mail/base/test/browser/browser_messageHeader.js` | `UI-006`, `UI-014`, `MIME-002`, `MIME-008` |
| Quick filter / search enter & restore | `mail/base/test/browser/browser_quickFilterBar.js` | `UI-013` |
| Nested `message/rfc822`, RFC 2047, RFC 2231, duplicate headers, HTML-only, multipart/related | `mailnews/mime/test/unit/` | `MIME-001` – `MIME-010` |
| Out-of-order threading, nested `Re:`/`Fwd:`, missing-root siblings, notification non-merge | `mailnews/db/msgdb/test/unit/test_threading.js` | `THREAD-001` – `THREAD-008` |
| Transient IMAP errors, `UIDVALIDITY`, `EXPUNGE` races, Gmail special-use | `mailnews/imap/test/unit/` | `SYNC-001` – `SYNC-008` |
