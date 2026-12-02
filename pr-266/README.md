# PR #266 — Reset all settings in Advanced, with backup offer and typed confirmation

- Upstream PR: https://github.com/pkb-rocks/plektra/pull/266
- Tested head: `ed686963` (in combined isolated QA build `985e93ad`)
- Device: Unihertz Titan 2 Elite (Android 16)
- Harness: [handqa](https://github.com/frdminc/handqa)
- Date: 2026-12-02
- Verdict: **PASS** (Reset flow + default preference check)

## Watch Online (Unlisted YouTube, with Chapters)

[![Plektra PR #268 & #266 — Titan 2 Elite QA](https://img.youtube.com/vi/NwjRF1Er1IQ/hqdefault.jpg)](https://youtu.be/NwjRF1Er1IQ?t=121)

- Reset dialog walkthrough (`2:01`): https://youtu.be/NwjRF1Er1IQ?t=121
- Default Enter newline behavior (`0:35`): https://youtu.be/us2uGSpuon4?t=35

## Recordings (GitHub Release `batch-263-266-267-268-2026-12-02`)

- [qa-batch-268-267-266-followup-final.mp4](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-263-266-267-268-2026-12-02/qa-batch-268-267-266-followup-final.mp4) (`Reset all settings` at `2:01`)
- [qa-batch-263-268-266-267-final.mp4](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-263-266-267-268-2026-12-02/qa-batch-263-268-266-267-final.mp4) (default Enter at `0:35`)
- Chapters: [runB-268-267-266-chapters.txt](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-263-266-267-268-2026-12-02/runB-268-267-266-chapters.txt) · [runA-263-266-chapters.txt](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-263-266-267-268-2026-12-02/runA-263-266-chapters.txt)
- Local chapter excerpts: [chapters.txt](chapters.txt)

## Summary

1. **Reset flow (`https://youtu.be/NwjRF1Er1IQ?t=121`):** Opened **Settings → Advanced**, tapped **Reset all settings**, tapped **Skip backup**, typed `reset` into the confirmation field, tapped **Reset**, and observed the `"Settings reset to defaults"` confirmation.
2. **Preferences check (`adb exec-out run-as`):** Verified `shared_prefs/plektra_prefs.xml` wiped configured user preferences back to defaults while preserving `tutorial_completed=true` and `last_seen_whats_new_version="26.09"`.
3. **Default typing behavior (`https://youtu.be/us2uGSpuon4?t=35`):** Typed `a`, `Enter`, `b` cleanly producing `"A\nB"`.
