# PR #216 — Add optional flying feedback for swipe-selected suggestions

- Upstream PR: https://github.com/pkb-rocks/plektra/pull/216
- Tested head: `68049f00` (in combined isolated QA candidate `e50d0c32`, `rocks.pkb.plektra.qa`)
- Device: Unihertz Titan 2 Elite (Android 16)
- Harness: [handqa](https://github.com/frdminc/handqa)
- Date: 2026-11-29
- Verdict: **PASS (swiped suggestion rises and fades cleanly with `animator_duration_scale=1`)**

## Watch Online (Unlisted YouTube, with Chapters)

[![Plektra PR #216 — Titan 2 Elite QA](https://img.youtube.com/vi/rSK_BwwdIPo/hqdefault.jpg)](https://youtu.be/rSK_BwwdIPo?t=34)

- Watch directly at chapter `0:34`: https://youtu.be/rSK_BwwdIPo?t=34

## Recordings (GitHub Release `batch-7prs-2026-11-29`)

- [batch-7prs-part1-2026-11-29.mp4](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-7prs-2026-11-29/batch-7prs-part1-2026-11-29.mp4)
- Chapters: [chapters.txt](chapters.txt)

## Summary

1. Opened `plektra://setting/trackpad.suggestion_swipe_animation` and enabled **Animate swiped suggestions** (with `animator_duration_scale=1`).
2. Focused `BenchActivity` body field, typed `hel`, and swiped up on the physical keyboard touchpad to accept a suggestion.
3. Confirmed the accepted word lifted above the suggestion bar and faded out cleanly while inserting text immediately (`PASS`).
