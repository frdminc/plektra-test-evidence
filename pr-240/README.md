# PR #240 — Backspace undoes any replacement and keeps the trailing space or punctuation

- Upstream PR: https://github.com/pkb-rocks/plektra/pull/240 (stacked on [PR #238](https://github.com/pkb-rocks/plektra/pull/238))
- Tested head: `ff218afa` (in combined QA candidate `93702d8e`, `rocks.pkb.plektra.qa`)
- Device: Unihertz Titan 2 Elite
- Harness: [handqa](https://github.com/frdminc/handqa)
- Date: 2026-11-26
- Verdict: **PASS (space & period boundary undo verified)**

## Watch Online (Unlisted YouTube, with Chapters)

[![Plektra PRs #238, #240, #242, #243 — Titan 2 Elite QA (Batch 3)](https://img.youtube.com/vi/W2dE854NeGc/hqdefault.jpg)](https://youtu.be/W2dE854NeGc)

- Batch 3 (space undo + re-apply, `0:00`–`0:28`): https://youtu.be/W2dE854NeGc
- Batch 1 (space & period undo, `1:34`–`2:34`): https://youtu.be/u8j5Rgiq7D8

## Recordings

- [Batch 3 Release (`batch-238-240-242-243-2026-11-26`)](https://github.com/frdminc/plektra-test-evidence/releases/tag/batch-238-240-242-243-2026-11-26)
- [Batch 1 Release (`batch-239-240-243-2026-11-26`)](https://github.com/frdminc/plektra-test-evidence/releases/tag/batch-239-240-243-2026-11-26)

## Summary

1. **Space boundary undo (Batch 1 & Batch 3):** `teh<Space>` → `the `, then `<Backspace>` issued `deleteSurroundingText(4, 0)` + `commitText("teh ")`, keeping the trailing space.
2. **Punctuation boundary undo (Batch 1):** `teh.` → `the.`, then `<Backspace>` issued `deleteSurroundingText(4, 0)` + `commitText("teh.")`, keeping the trailing period.
