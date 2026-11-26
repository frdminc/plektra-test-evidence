# PR #238 — Allow undone replacements to apply again once typing continues

- Upstream PR: https://github.com/pkb-rocks/plektra/pull/238
- Tested head: `8991198e` (in combined QA candidate `93702d8e`, `rocks.pkb.plektra.qa`)
- Device: Unihertz Titan 2 Elite
- Harness: [handqa](https://github.com/frdminc/handqa)
- Date: 2026-11-26
- Verdict: **PASS**

## Watch Online (Unlisted YouTube, with Chapters)

[![Plektra PRs #238, #240, #242, #243 — Titan 2 Elite QA (Batch 3)](https://img.youtube.com/vi/W2dE854NeGc/hqdefault.jpg)](https://youtu.be/W2dE854NeGc)

- Watch: https://youtu.be/W2dE854NeGc (Chapter 1 covers PR #238 + #240 from `0:00` to `0:28`)

## Recordings (GitHub Release `batch-238-240-242-243-2026-11-26`)

- [handqa-20261126-152014.mp4](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-238-240-242-243-2026-11-26/handqa-20261126-152014.mp4) — full recorded Batch 3 run with voice narration, key/touch overlay, and terminal panel
- [batch3_followup_238_242_243-final.mp4](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-238-240-242-243-2026-11-26/batch3_followup_238_242_243-final.mp4) — passing-clips cut
- Chapters: [chapters.txt](chapters.txt)

## Summary

Verified via `handqa` `InputConnection` trace (`t e h <Space> <Backspace> t e h <Space> o k` → `teh the ok`):
1. First `teh<Space>`: `deleteSurroundingText(3, 0)` + `commitText("the")` + `commitText(" ")`.
2. `<Backspace>`: `deleteSurroundingText(4, 0)` + `commitText("teh ")` (undid replacement while preserving trailing space).
3. Second `teh<Space>` after continuing to type: `deleteSurroundingText(3, 0)` + `commitText("the")` + `commitText(" ")` (replacement applied again cleanly), followed by `ok` → `teh the ok`.
