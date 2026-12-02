# PR #267 — Hardware key remaps with a right Shift and Enter swap

- Upstream PR: https://github.com/pkb-rocks/plektra/pull/267
- Tested head: `048d1193` (in combined isolated QA build `985e93ad`)
- Device: Unihertz Titan 2 Elite (Android 16)
- Harness: [handqa](https://github.com/frdminc/handqa)
- Date: 2026-12-02
- Verdict: **PASS** (Settings toggle + `MainActivity` key tester + `QAPROBE` bidirectional remap telemetry)

## Watch Online (Unlisted YouTube, with Chapters)

[![Plektra PR #267 (Hardware Key Remaps) — Titan 2 Elite QA](https://img.youtube.com/vi/d9Sew_jc0I0/hqdefault.jpg)](https://youtu.be/d9Sew_jc0I0)

- Dedicated PR #267 run (Toggle + `MainActivity` key tester): https://youtu.be/d9Sew_jc0I0
- Earlier Settings & key-tester views (`0:51`–`2:01`): https://youtu.be/NwjRF1Er1IQ?t=51

## Recordings (GitHub Release `batch-263-266-267-268-2026-12-02`)

- [qa-pr267-mini-final.mp4](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-263-266-267-268-2026-12-02/qa-pr267-mini-final.mp4)
- [qa-batch-268-267-266-followup-final.mp4](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-263-266-267-268-2026-12-02/qa-batch-268-267-266-followup-final.mp4)
- Chapters: [runC-267-chapters.txt](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-263-266-267-268-2026-12-02/runC-267-chapters.txt) · [runB-268-267-266-chapters.txt](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-263-266-267-268-2026-12-02/runB-268-267-266-chapters.txt)
- Local chapter excerpts: [chapters.txt](chapters.txt)

## Summary

1. **Settings toggle (`T1`, `0:00`):** Opened `plektra://setting/hardware.key_remap.swap_shift_right_enter` and enabled **Swap right Shift and Enter** under **Key remapping**. Verified `hardware_key_remaps` stored `{"v":1,"profiles":{"titan2elite_qwerty":{"rules":[{"match":"scan","scan":54,"key":60,"to":66},{"match":"key","key":66,"to":60}]}}}`.
2. **`BenchActivity` bidirectional `QAPROBE` verification:** Confirmed active IME telemetry (`seq 638`, `644`–`668`) with both directions executing end to end:
   - Physical bottom-right `ENTER` (`code=66`, `scan=28`, `stage:pre`) remapped cleanly via `sendKeyEvent` + `stage:post` to `SHIFT_RIGHT` (`code=60`, `meta=129`).
   - Physical right-side `Shift` (`scan=54`, `stage:pre`) remapped cleanly via `sendKeyEvent` + `stage:post` to `ENTER` (`code=66`, `scan=28`, inserting `"\n"`).
3. **`MainActivity` key tester (`T3`, `0:14`):** Tapped right-side `Shift` and bottom-right `Enter` on Plektra's built-in key tester and confirmed both highlighted as swapped.
