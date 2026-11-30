# PR #215 — fix: clear Shift one-shot after Shift is used as a chord

- Upstream PR: https://github.com/pkb-rocks/plektra/pull/215
- Tested head: `6753f7dd` (in combined isolated QA candidate `e50d0c32`, `rocks.pkb.plektra.qa`)
- Device: Unihertz Titan 2 Elite (Android 16)
- Harness: [handqa](https://github.com/frdminc/handqa)
- Date: 2026-11-29
- Verdict: **PASS (Shift+Space chord cleared one-shot → `' hi'`)**

## Watch Online (Unlisted YouTube, with Chapters)

[![Plektra PR #215 — Titan 2 Elite QA](https://img.youtube.com/vi/rzhWtMkr324/hqdefault.jpg)](https://youtu.be/rzhWtMkr324)

- Watch directly at chapter `0:00`: https://youtu.be/rzhWtMkr324

## Recordings (GitHub Release `batch-7prs-2026-11-29`)

- [batch-7prs-part2-2026-11-29.mp4](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-7prs-2026-11-29/batch-7prs-part2-2026-11-29.mp4)
- Chapters: [chapters.txt](chapters.txt)

## Summary

1. Focused `BenchActivity` plain field on English QWERTY.
2. Held `Shift` while tapping `Space`, released `Shift`, then typed `hi` (`keys: ⇧(held) ␣ h i`).
3. Confirmed the Shift indicator cleared on release and `h` stayed lowercase (`expected ' hi' | box ' hi'`, `PASS`).
