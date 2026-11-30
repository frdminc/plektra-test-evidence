# PR #261 — Keep bottom modifier LEDs visible above IME caption bar (Issue #154)

- Upstream PR: https://github.com/pkb-rocks/plektra/pull/261
- Upstream Issue: https://github.com/pkb-rocks/plektra/issues/154
- Tested head: `8cd74e74` (in combined isolated QA candidate `55709899`, `rocks.pkb.plektra.qa`)
- Device: Unihertz Titan 2 Elite (Android 16)
- Harness: [handqa](https://github.com/frdminc/handqa)
- Date: 2026-11-29
- Verdict: **PASS**

## Watch Online (Unlisted YouTube, with Chapters)

[![Plektra Issue #154 (Bottom LEDs above IME Caption Bar) — Titan 2 Elite QA](https://img.youtube.com/vi/R2m5Kpz-q90/hqdefault.jpg)](https://youtu.be/R2m5Kpz-q90)

- Watch: https://youtu.be/R2m5Kpz-q90

## Recordings (GitHub Release `batch-154-228-2026-11-29`)

- [handqa-20261129-210951.mp4](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-154-228-2026-11-29/handqa-20261129-210951.mp4)
- Chapters: [chapters.txt](chapters.txt)

## Summary

1. Enabled Android's system IME caption bar (`system hide_ime_caption_bar=0`) and turned OFF Plektra's *Hide navigation bar below Plektra* while keeping *Bottom Strip LEDs* ON.
2. Focused `BenchActivity`, tapped left `Shift` once, and verified Android's bottom navigation caption bar (`⌄` / `⌨`) appeared at the bottom while Plektra's blue Shift bottom modifier LEDs rendered clearly and unclipped directly above it, then returned to inactive gray after typing `Ok` (`PASS`).
3. Also verified zero regression with the caption bar hidden (see `handqa-20261129-210250.mp4` T2).
