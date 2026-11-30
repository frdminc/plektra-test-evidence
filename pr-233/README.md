# PR #233 — Keep cursor and selection navigation working across clipped editor text

- Upstream PR: https://github.com/pkb-rocks/plektra/pull/233
- Tested head: `3eea53fa` (in combined isolated QA candidate `e50d0c32`, `rocks.pkb.plektra.qa`)
- Device: Unihertz Titan 2 Elite (Android 16)
- Harness: [handqa](https://github.com/frdminc/handqa)
- Date: 2026-11-29
- Verdict: **PASS (long-field `Ctrl+N` word nav and `Ctrl+U` word select across clipped text)**

## Watch Online (Unlisted YouTube, with Chapters)

[![Plektra PR #233 — Titan 2 Elite QA](https://img.youtube.com/vi/rSK_BwwdIPo/hqdefault.jpg)](https://youtu.be/rSK_BwwdIPo)

- Watch directly at chapter `0:00`: https://youtu.be/rSK_BwwdIPo

## Recordings (GitHub Release `batch-7prs-2026-11-29`)

- [batch-7prs-part1-2026-11-29.mp4](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-7prs-2026-11-29/batch-7prs-part1-2026-11-29.mp4)
- Chapters: [chapters.txt](chapters.txt)

## Summary

1. Prefilled `BenchActivity` body field with long multi-word text.
2. Invoked `Ctrl+N` (`move_word_left`) twice and `Ctrl+U` (`expand_selection_word_left`) once.
3. Confirmed cursor movement and word selection stayed accurate without jumping to offset 0 (`PASS`).
