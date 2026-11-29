# PR #257 — Improve contrast of clipboard button entry count badge (Issue #229)

- Upstream PR: https://github.com/pkb-rocks/plektra/pull/257
- Tested head: `346f75bf` (in combined isolated QA candidate `006e57b9`, `rocks.pkb.plektra.qa`)
- Device: Unihertz Titan 2 Elite
- Harness: [handqa](https://github.com/frdminc/handqa)
- Date: 2026-11-29
- Verdict: **PASS**

## Summary

1. Copied synthetic entries (`clip one`, `clip two`) via `<Ctrl+A>` / `<Ctrl+C>` in `BenchActivity` (both verified via `handqa` clipboard verification).
2. Confirmed on device that the clipboard entry count renders inside a crisp high-contrast rounded pill with a 1dp button-surface cutout border clearly separated from the clipboard icon strokes.
