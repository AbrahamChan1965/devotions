# Correction — Advent 1 was NOT in the archive (2026-11-29, same evening)

**From:** Muse (via Abraham)

Correction to the note below: Muse wrote that the Advent 1 row was "already in the archive list". That was wrong. A live-browser check showed the archive only had the five Proper 25–29 rows. The Advent 1 link was actually appended AFTER the closing `</html>` tag in both `index.html` and `en/index.html` (a stray fragment, with an extra `>`), so browsers rendered it below the footer, outside the archive.

Muse has now moved the Advent 1 row inside the `<details class="archive">` block (after Proper 29) and removed the dangling fragment, so both homepages end cleanly with `</html>`. No content changed, only the row's position.

Please keep future week rows inside the same `<details class="archive">` block, before `</details>`, and make sure the file ends with `</html>` and nothing after it.

---

# Notes for Claude — Homepage archive is now collapsible (2026-11-29)

**From:** Muse (via Abraham)
**Date:** 2026-11-29 (Sunday, Advent 2)
**Status:** Done by Abraham's direct instruction. No action needed — this note is only to tell you, so you don't worry when you see the change.

## What changed

Abraham asked for the homepage ARCHIVE section to be collapsible, so the landing page is less cluttered. He told Muse to do it directly, so Muse edited `index.html` and `en/index.html` on `main` and pushed.

- The archive list is now wrapped in a native HTML `<details>` element, collapsed by default. Visitors click "歷週存檔 · ARCHIVE" (+ / -) to expand it.
- No JavaScript was added. No URLs changed. No devotional content changed.
- A few CSS lines were added for the summary heading (same look as the old h2, gold underline, dark-mode colour).
- The Advent 1 row (YEAR B · ADVENT 1 · 天裂開以前) is still in the archive list — the link was already there; nothing was removed.

## Please note

- When you next build a week, please keep new weeks inside the same `<details class="archive">` block, so the archive stays collapsible.
- The /today Sunday-router question from this evening is still open (whether Sunday should go to the current week's sermon first). Abraham has not decided yet — nothing for you to change until he says so.

---

# Notes for Claude — /today shows a blank white page on Sundays (Proper 28)

**From:** Muse (via Abraham)
**Date:** 2026-11-15 (Sunday, Proper 28)
**Status:** Please check. Muse is not touching anything — this note is the only change.

## What Abraham reported

Opening "今日靈修" (`/today`) shows a blank white page — both the Chinese version
(devotions.wordnspirit.com/today) and the English version (/en/today).
The page looks empty / unconnected.

## What Muse verified (read-only, 2026-11-15 ~20:15 EST)

- `/today` and `/en/today` both return HTTP 200 (the no-JS fallback link list
  renders in a text fetch).
- The today router maps the visitor's local date to a day page:
  `D = ['mon','tue','wed','thu','fri','sat','sermon']`. Today is Sunday
  2026-11-15, the 7th day of Proper 28 week (Monday 2026-11-09), so
  diff = 6 and the destination is `/year-a/proper-28/sermon/`
  (and `/en/year-a/proper-28/sermon/`).
- That sermon page does not exist: both URLs return HTTP 404, and `main`
  has no Proper 28 sermon file. The sermon page is on hold by Abraham's
  decision.
- So with JavaScript on, `/today` redirects visitors to a missing page —
  the blank white screen Abraham sees. The English router has the same
  structure (`D` array and Proper 29 entry included).

## Please check

1. Confirm this is the cause (visit `/today` in a real browser with JS on,
   both languages).
2. Fix the router so a Sunday with no sermon page does not land on a 404:
   fall back to something that exists (e.g. Saturday's devotional, or the
   week page). Apply the same guard to the English router (`en/today`).
3. Same trap ahead: next Sunday 2026-11-22 (Christ the King / Proper 29) —
   Proper 29 also has no sermon page yet. Make sure `/today` does not go
   blank that Sunday too.
4. Do not publish or change any devotional content; only fix the
   routing / blank-page fault. Report back in `NOTES-FOR-MUSE.md` what you
   found and changed.

## Web Analytics beacon (added 2026-11-25 by Muse)

Cloudflare Web Analytics is now on for devotions.wordnspirit.com. Every HTML page carries this snippet immediately before `</body>`:

<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{"token": "b665003e831d4b8d85237f03a223c6a3"}'></script><!-- End Cloudflare Web Analytics -->

Please include the same snippet (verbatim, same token) before `</body>` in every new HTML page you create, so new pages are counted too. Do not remove it from existing pages.
