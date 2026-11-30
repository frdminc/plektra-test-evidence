# PR #220 — fix(suggestions): show auto-capitalization case in the suggestion label

- Upstream PR: https://github.com/pkb-rocks/plektra/pull/220
- Tested head: `de324a1f` (in combined isolated QA candidate `e50d0c32`, `rocks.pkb.plektra.qa`)
- Device: Unihertz Titan 2 Elite (Android 16)
- Harness: [handqa](https://github.com/frdminc/handqa)
- Date: 2026-11-29
- Verdict: **PASS (sentence-start suggestion capitalized `'The'` → `'The cat'`)**

## Watch Online (Unlisted YouTube, with Chapters)

[![Plektra PR #220 — Titan 2 Elite QA](https://img.youtube.com/vi/rzhWtMkr324/hqdefault.jpg)](https://youtu.be/rzhWtMkr324?t=23)

- Watch directly at chapter `0:23`: https://youtu.be/rzhWtMkr324?t=23

## Recordings (GitHub Release `batch-7prs-2026-11-29`)

- [batch-7prs-part2-2026-11-29.mp4](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-7prs-2026-11-29/batch-7prs-part2-2026-11-29.mp4)
- Chapters: [chapters.txt](chapters.txt)

## Summary

1. Focused `BenchActivity` sentence-capitalized body field with auto-capitalize enabled.
2. Typed `th`, confirmed the suggestion bar displayed capitalized `The` (not lowercase `the`), tapped `The`, and typed `cat`.
3. Confirmed final output matched (`expected 'The cat' | box 'The cat'`, `PASS`).
