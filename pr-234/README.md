# PR #234 — Publish settings files atomically

- Upstream PR: https://github.com/pkb-rocks/plektra/pull/234
- Tested head: `f2a747b242e9790a76c5e77981c538626b47a258`
- Device: Unihertz Titan 2 Elite (side-by-side QA build)
- Harness: [handqa](https://github.com/frdminc/handqa)
- Date: 2026-11-26
- Verdict: **PASS (3/3)**

## Watch Online (Unlisted YouTube, with Chapters)

[![Plektra PR #234 — Titan 2 Elite QA (atomic settings baseline)](https://img.youtube.com/vi/MgZV6y31YWo/hqdefault.jpg)](https://youtu.be/MgZV6y31YWo)

- Watch: https://youtu.be/MgZV6y31YWo

## Recordings (GitHub Release `pr-234-2026-11-26`)

- [pr234_batch1_baseline-final.mp4](https://github.com/frdminc/plektra-test-evidence/releases/download/pr-234-2026-11-26/pr234_batch1_baseline-final.mp4) — passing-clips final cut (4.9 MB)
- [handqa-20261126-111418.mp4](https://github.com/frdminc/plektra-test-evidence/releases/download/pr-234-2026-11-26/handqa-20261126-111418.mp4) — full recorded run with voice narration, key/touch overlay, and terminal panel (5.8 MB)
- Chapters: [chapters.txt](chapters.txt)

## Summary

1. **Trial 1 (`pr234_baseline`):** typed `atomic check` cleanly (22.4 wpm).
2. **Trial 2 (`pr234_baseline`):** typed `hello` and verified `Ctrl+A` / `Ctrl+C` (19.9 wpm).
3. **Trial 3 (`pr234_baseline`):** verified Plektra keyboard bar visible and typed `bar seen` (13.8 wpm).
4. **Persistence check across `am force-stop`:** verified valid JSON in `files/ctrl_key_mappings.json` (1422 B) and `files/user_defaults.json` (99 B, 3 entries), with zero leftover `*.tmp*` staging files.
