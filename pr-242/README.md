# PR #242 — Honor advertised and custom editor actions in configured Enter send (#184)

- Upstream PR: https://github.com/pkb-rocks/plektra/pull/242
- Addresses (partial): https://github.com/pkb-rocks/plektra/issues/184
- Tested head: `d847bed1` (in combined QA candidate `93702d8e`, `rocks.pkb.plektra.qa`)
- Device: Unihertz Titan 2 Elite
- Harness: [handqa](https://github.com/frdminc/handqa)
- Date: 2026-11-26
- Verdict: **PASS (`performEditorAction(search)` verified on Search field)**

## Watch Online (Unlisted YouTube, with Chapters)

[![Plektra PRs #238, #240, #242, #243 — Titan 2 Elite QA (Batch 3)](https://img.youtube.com/vi/W2dE854NeGc/hqdefault.jpg)](https://youtu.be/W2dE854NeGc)

- Watch: https://youtu.be/W2dE854NeGc (Chapter 3 covers PR #242 from `0:42`)

## Recordings (GitHub Release `batch-238-240-242-243-2026-11-26`)

- [handqa-20261126-152014.mp4](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-238-240-242-243-2026-11-26/handqa-20261126-152014.mp4) — full recorded Batch 3 run
- [batch3_followup_238_242_243-final.mp4](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-238-240-242-243-2026-11-26/batch3_followup_238_242_243-final.mp4) — passing-clips cut

## Summary

With `app_enter_behavior_enabled=true` and `dev.hitlbar.overlay` configured to `enter_send_shift_newline` + `sendStrategy=editor_action`, typing `q`, pressing `<Enter>`, then typing `ok` in `BenchActivity`'s `probe_search` field logged `finishComposingText()` + `performEditorAction({'action': 'search'})` (no newline inserted; final text `qok`).
