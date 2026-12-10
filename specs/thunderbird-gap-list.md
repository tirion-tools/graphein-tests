# Thunderbird Scenario Cross-Reference & Expansion Queue

We track high-value email-client scenarios from Thunderbird's public test suites (`comm-central`) — focusing on protocol, MIME, threading, and real-user UI behaviors rather than Gecko/XUL internals.

## Covered today

| Area | Thunderbird reference | `mail-conformance` IDs |
| --- | --- | --- |
| Row context menu (full width, multi-select, switch while open) | `mail/base/test/browser/browser_mailContext.js` | `UI-001`, `UI-002`, `UI-003` |
| Thread-tree selection & virtualized scrolling | `mail/base/test/browser/browser_threadTree.js` | `UI-005`, `UI-007` |
| Header actions & unsubscribe link gating | `mail/base/test/browser/browser_messageHeader.js` | `UI-006`, `MIME-002` |
| Duplicate header smuggling & malformed multipart | `mailnews/mime/test/unit/` | `MIME-001`, `MIME-003` |
| Transient IMAP error handling & recovery | `mailnews/imap/test/unit/` | `SYNC-001`, `SYNC-002`, `SYNC-003` |

## Queued high-value additions

1. **MIME & RFC 2047 torture specimens** (`mailnews/mime/test/unit/`):
   - Nested `message/rfc822` forwarding chains (3+ levels deep)
   - Unknown/broken charsets (`windows-1252` misdeclared as `iso-8859-1`, raw UTF-8 in RFC 2047 headers)
   - RFC 2231 continuations & percent-encoded attachment filenames (`filename*0*=UTF-8''...`)
   - Duplicate/conflicting `Content-Type` and `Content-Disposition` headers
2. **IMAP server quirk scenarios** (`mailnews/imap/test/unit/`):
   - `UIDVALIDITY` change mid-session (clean folder resync without data loss or duplicate rows)
   - Server `EXPUNGE` racing with client flag/move mutations
   - Gmail `\All` / `\Trash` / `\Spam` special-use mapping and cross-folder label deletion
3. **Message-list & keyboard edge cases** (`mail/base/test/browser/browser_threadTree*`):
   - Deleting the currently focused row advances focus cleanly to the next surviving row
   - Collapsing/expanding a thread preserves selection and focus without losing scroll position
   - Quick-filter + search clear restores previous folder selection and scroll anchor
