# PR #254 — fix(privacy): respect no-personalized-learning and #217 in emoji/symbol recents

- Upstream PR: https://github.com/pkb-rocks/plektra/pull/254
- Tested head: `3cea7eb0` (in combined isolated QA candidate `e50d0c32`, `rocks.pkb.plektra.qa`)
- Device: Unihertz Titan 2 Elite (Android 16)
- Harness: [handqa](https://github.com/frdminc/handqa)
- Date: 2026-11-29
- Verdict: **PASS (password field emoji pick not added to Recents)**

## Watch Online (Unlisted YouTube, with Chapters)

[![Plektra PR #254 — Titan 2 Elite QA](https://img.youtube.com/vi/rSK_BwwdIPo/hqdefault.jpg)](https://youtu.be/rSK_BwwdIPo?t=137)

- Watch directly at chapter `2:17`: https://youtu.be/rSK_BwwdIPo?t=137

## Recordings (GitHub Release `batch-7prs-2026-11-29`)

- [batch-7prs-part1-2026-11-29.mp4](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-7prs-2026-11-29/batch-7prs-part1-2026-11-29.mp4)
- Chapters: [chapters.txt](chapters.txt)

## Summary

1. Focused `BenchActivity` password field (`probe_password`) and opened the emoji picker.
2. Selected a previously unused emoji, then reopened the emoji picker.
3. Confirmed the picked emoji was **not** added to Recents (`PASS`).
