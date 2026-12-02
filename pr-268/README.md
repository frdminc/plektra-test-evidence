# PR #268 — Software Ctrl beats an active Alt layer (Issue #265)

- Upstream PR: https://github.com/pkb-rocks/plektra/pull/268
- Upstream Issue: https://github.com/pkb-rocks/plektra/issues/265
- Tested head: `1ab180cb` (in combined isolated QA build `985e93ad`)
- Device: Unihertz Titan 2 Elite (Android 16)
- Harness: [handqa](https://github.com/frdminc/handqa)
- Date: 2026-12-02
- Verdict: **PASS** (`2/2` device trials)

## Watch Online (Unlisted YouTube, with Chapters)

[![Plektra PR #268 & #266 — Titan 2 Elite QA](https://img.youtube.com/vi/NwjRF1Er1IQ/hqdefault.jpg)](https://youtu.be/NwjRF1Er1IQ)

- Watch: https://youtu.be/NwjRF1Er1IQ (`0:00`–`0:51`)

## Recordings (GitHub Release `batch-263-266-267-268-2026-12-02`)

- [qa-batch-268-267-266-followup-final.mp4](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-263-266-267-268-2026-12-02/qa-batch-268-267-266-followup-final.mp4)
- [runB-268-267-266-chapters.txt](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-263-266-267-268-2026-12-02/runB-268-267-266-chapters.txt)
- Local chapter excerpts: [chapters.txt](chapters.txt)

## Summary

1. **Software `⌃+a` over active `Alt` one-shot (`T1`, `0:00`, `15.2 WPM`):** Prefilled `'old'`, tapped physical `Alt` once, tapped touch `⌃` (bottom row) then touch `a`, and typed `plum`. `QAPROBE` confirmed `ALT_RIGHT` -> `performContextMenuAction id=16908319` (`selectAll` `[0..3]`) -> `"Plum"` replaced `'old'` with zero `@` inserted.
2. **Software `⌃+a` over latched `Alt` (`T2`, `0:27`, `14.7 WPM`):** Prefilled `'seed'`, double-tapped `Alt` to latch, tapped touch `⌃` then touch `a`, unlatched `Alt`, and typed `ok`. `QAPROBE` confirmed double `ALT_RIGHT` -> `performContextMenuAction id=16908319` (`selectAll` `[0..4]`) -> `ALT_RIGHT` unlatch -> `"Ok"` replaced `'seed'` cleanly.
