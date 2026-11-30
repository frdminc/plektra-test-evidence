# PR #117 — feat(long-press): keep holding to step to a second long-press character (#111)

- Upstream PR: https://github.com/pkb-rocks/plektra/pull/117
- Tested head: `ad0a62c1` (in combined isolated QA candidate `e50d0c32`, `rocks.pkb.plektra.qa`)
- Device: Unihertz Titan 2 Elite (Android 16)
- Harness: [handqa](https://github.com/frdminc/handqa)
- Date: 2026-11-29
- Verdict: **PASS (keep-holding stepped E → 2 → e across two steps)**

## Watch Online (Unlisted YouTube, with Chapters)

[![Plektra PR #117 — Titan 2 Elite QA](https://img.youtube.com/vi/rzhWtMkr324/hqdefault.jpg)](https://youtu.be/rzhWtMkr324?t=47)

- Watch directly at chapter `0:47`: https://youtu.be/rzhWtMkr324?t=47

## Recordings (GitHub Release `batch-7prs-2026-11-29`)

- [batch-7prs-part2-2026-11-29.mp4](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-7prs-2026-11-29/batch-7prs-part2-2026-11-29.mp4)
- Chapters: [chapters.txt](chapters.txt)

## Summary

1. Opened `plektra://setting/modifiers.long_press_cycle_next` and set **Keep holding for** to a second step (`shift`).
2. Focused `BenchActivity` plain field, pressed and held `e` continuously through the first step into the second step.
3. Confirmed the character stepped cleanly across both stages (`E` → `2` → `e`, `PASS`).
