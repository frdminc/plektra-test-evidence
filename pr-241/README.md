# PR #241 — Suggestions without automatic correction (#185)

- Upstream PR: https://github.com/pkb-rocks/plektra/pull/241
- Addresses: https://github.com/pkb-rocks/plektra/issues/185
- Tested head: `8d72068e` (in combined QA candidate `93702d8e`, `rocks.pkb.plektra.qa`)
- Device: Unihertz Titan 2 Elite
- Harness: [handqa](https://github.com/frdminc/handqa)
- Date: 2026-11-26
- Verdict: **PASS**

## Watch Online (Unlisted YouTube, with Chapters)

[![Plektra PR #241 (#185) — Titan 2 Elite QA (suggestions without autocorrect)](https://img.youtube.com/vi/pPnZV45C9K0/hqdefault.jpg)](https://youtu.be/pPnZV45C9K0)

- Watch: https://youtu.be/pPnZV45C9K0 (Chapter 1 covers PR #241 from `0:00` to `0:31`)

## Recordings (GitHub Release `pr-241-2026-11-26`)

- [handqa-20261126-150508.mp4](https://github.com/frdminc/plektra-test-evidence/releases/download/pr-241-2026-11-26/handqa-20261126-150508.mp4) — full recorded Batch 2 run with voice narration, key/touch overlay, and terminal panel
- [batch2_prs_241_242-final.mp4](https://github.com/frdminc/plektra-test-evidence/releases/download/pr-241-2026-11-26/batch2_prs_241_242-final.mp4) — passing-clips cut
- Chapters: [chapters.txt](chapters.txt)

## Summary

1. **Suggestions-only matrix (`experimental_suggestions_enabled=true`, `suggestions_enabled=true`, `auto_replace_on_space_enter=false`, auto-cap OFF):** typed `john bc teh` in `BenchActivity` `probe_body` — text remained `john bc teh` with zero forced capitalization (`John`/`BC`) and zero automatic replacement (`the`), while spelling suggestions remained active on the keyboard bar.
2. Paired with upstream `Android CI` 2/2 green unit tests covering the `AutoCorrectionCategoryScreen` hierarchy, disabled-state explanation in all 11 locales, and max-distance slider gating.
