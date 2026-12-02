# PR #263 — Preserve Enter scanCode and uptimeMillis in App Enter Send (Issue #259)

- Upstream PR: https://github.com/pkb-rocks/plektra/pull/263
- Upstream Issue: https://github.com/pkb-rocks/plektra/issues/259
- Tested head: `e05919de` (in combined isolated QA build `985e93ad`)
- Device: Unihertz Titan 2 Elite (Android 16)
- Harness: [handqa](https://github.com/frdminc/handqa)
- Date: 2026-12-02
- Verdict: **PASS** (`2/2` device trials)

## Watch Online (Unlisted YouTube, with Chapters)

[![Plektra PR #263 & #266 — Titan 2 Elite QA](https://img.youtube.com/vi/us2uGSpuon4/hqdefault.jpg)](https://youtu.be/us2uGSpuon4)

- Watch: https://youtu.be/us2uGSpuon4 (`0:00`–`0:35`)

## Recordings (GitHub Release `batch-263-266-267-268-2026-12-02`)

- [qa-batch-263-268-266-267-final.mp4](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-263-266-267-268-2026-12-02/qa-batch-263-268-266-267-final.mp4)
- [runA-263-266-chapters.txt](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-263-266-267-268-2026-12-02/runA-263-266-chapters.txt)
- Local chapter excerpts: [chapters.txt](chapters.txt)

## Summary

1. **Box 1 (`Body`) + `PLAIN_ENTER` (`T1`, `0:00`):** Enabled `PLAIN_ENTER` behavior in Preferences for the QA bench app, typed `hi`, and pressed hardware `Enter`. `QAPROBE` logged `ENTER` (`code=66`, `scan=28`) routed cleanly through `stage:pre -> stage:post`, committing `"Hi"` while focus remained in `body`.
2. **Box 4 (`Email`) single-step focus advance (`T2`, `0:18`):** Typed `ok` in the single-line `Email` field and pressed hardware `Enter`. `QAPROBE` confirmed `ENTER` (`code=66`, `scan=28`) advanced focus in a single step directly from `email` to `password` with the overlay bar visible (`"ok"`).
