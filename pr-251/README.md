# PR #251 — fix(emoji): bypass browse scroll guard for recents refresh in search mode

- Upstream PR: https://github.com/pkb-rocks/plektra/pull/251
- Tested head: `d1cbb5af` (in combined isolated QA candidate `e50d0c32`, `rocks.pkb.plektra.qa`)
- Device: Unihertz Titan 2 Elite (Android 16)
- Harness: [handqa](https://github.com/frdminc/handqa)
- Date: 2026-11-29
- Verdict: **PASS (emoji search grid kept scroll position after picking an emoji)**

## Watch Online (Unlisted YouTube, with Chapters)

[![Plektra PR #251 — Titan 2 Elite QA](https://img.youtube.com/vi/rSK_BwwdIPo/hqdefault.jpg)](https://youtu.be/rSK_BwwdIPo?t=98)

- Watch directly at chapter `1:38`: https://youtu.be/rSK_BwwdIPo?t=98

## Recordings (GitHub Release `batch-7prs-2026-11-29`)

- [batch-7prs-part1-2026-11-29.mp4](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-7prs-2026-11-29/batch-7prs-part1-2026-11-29.mp4)
- Chapters: [chapters.txt](chapters.txt)

## Summary

1. Opened the emoji picker from the keyboard bar in `BenchActivity` and searched `face`.
2. Scrolled down past the top row and tapped an emoji.
3. Confirmed the search grid remained scrolled in place while Recents updated (`PASS`).
