# PR #149 — Screen trackpad in user-chosen terminal apps (stacked on #118)

- Upstream PR: https://github.com/pkb-rocks/plektra/pull/149
- Tested head: `714ee7dd` (in combined isolated QA candidate `006e57b9`, `rocks.pkb.plektra.qa`)
- Device: Unihertz Titan 2 Elite
- Harness: [handqa](https://github.com/frdminc/handqa)
- Date: 2026-11-29
- Verdict: **PASS**

## Watch Online (Unlisted YouTube, with Chapters)

[![Plektra PRs #256 & #149 — Titan 2 Elite QA](https://img.youtube.com/vi/NjaqhgCPY6Q/hqdefault.jpg)](https://youtu.be/NjaqhgCPY6Q)

- Watch: https://youtu.be/NjaqhgCPY6Q (Chapters 4–5 cover PR #149 from `2:04` onward)

## Recordings (GitHub Release `batch-149-255-256-257-258-2026-11-29`)

- [handqa-20261129-145426.mp4](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-149-255-256-257-258-2026-11-29/handqa-20261129-145426.mp4)
- Chapters: [chapters.txt](chapters.txt)

## Summary

1. Opened `plektra://setting/screen_trackpad.terminal_apps`: confirmed **Terminal apps** section renders cleanly and `screen_trackpad_enabled="true"` + `screen_trackpad_step_px="20"` persisted.
2. In `BenchActivity` prefilled with `"hello world"`, holding Space and swiping left on screen emitted virtual `DPAD_LEFT` key events stepping cursor selection cleanly `11 → 10 → 9 → 8 → 7 → 6` (`hello |world`) and inserted `x` → `"hello xworld"`.
