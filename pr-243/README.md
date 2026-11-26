# PR #243 — Smart modifier toggle switches latched Alt and Ctrl off by context

- Upstream PR: https://github.com/pkb-rocks/plektra/pull/243
- Tested head: `e8ac53b5` (in combined QA candidate `93702d8e`, `rocks.pkb.plektra.qa`)
- Device: Unihertz Titan 2 Elite
- Harness: [handqa](https://github.com/frdminc/handqa)
- Date: 2026-11-26
- Verdict: **PASS (Smart Alt after `(` and Smart Ctrl after `Ctrl+C` both verified)**

## Watch Online (Unlisted YouTube, with Chapters)

[![Plektra PRs #238, #240, #242, #243 — Titan 2 Elite QA (Batch 3)](https://img.youtube.com/vi/W2dE854NeGc/hqdefault.jpg)](https://youtu.be/W2dE854NeGc)

- Batch 3 (Smart Ctrl off after `Ctrl+C`, `0:28`–`0:42`): https://youtu.be/W2dE854NeGc
- Batch 1 (Smart Alt off after `(`, `2:34`–`3:04`): https://youtu.be/u8j5Rgiq7D8

## Recordings

- [Batch 3 Release (`batch-238-240-242-243-2026-11-26`)](https://github.com/frdminc/plektra-test-evidence/releases/tag/batch-238-240-242-243-2026-11-26)
- [Batch 1 Release (`batch-239-240-243-2026-11-26`)](https://github.com/frdminc/plektra-test-evidence/releases/tag/batch-239-240-243-2026-11-26)

## Summary

1. **Smart Alt off after opening bracket (`smart_alt_off_after_opening=true`, Batch 1 T7):** double-tapped Alt to lock, typed `(`, then immediately typed `hi` → Alt switched off automatically and committed `(hi`.
2. **Smart Ctrl off after shortcut (`ctrl_tap_latches=true`, `smart_ctrl_off_after_shortcut=true`, Batch 3 T2):** single-tapped `Fn` (`Ctrl`), tapped `c` (`performContextMenuAction(16908321)` = Copy), then typed `x` → Ctrl switched off automatically and committed literal `x` (`hellox`, 30.9 wpm).
