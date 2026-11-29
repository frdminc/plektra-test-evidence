# PR #256 — Drag to swap keys in the layer editors (Flux `fc3ca9e7` port)

- Upstream PR: https://github.com/pkb-rocks/plektra/pull/256
- Tested head: `cd05a99c` (in combined isolated QA candidate `006e57b9`, `rocks.pkb.plektra.qa`)
- Device: Unihertz Titan 2 Elite
- Harness: [handqa](https://github.com/frdminc/handqa)
- Date: 2026-11-29
- Verdict: **PASS**

## Watch Online (Unlisted YouTube, with Chapters)

[![Plektra PRs #256 & #149 — Titan 2 Elite QA](https://img.youtube.com/vi/NjaqhgCPY6Q/hqdefault.jpg)](https://youtu.be/NjaqhgCPY6Q)

- Watch: https://youtu.be/NjaqhgCPY6Q (Chapter 1 covers PR #256 from `0:00` to `1:11`)

## Recordings (GitHub Release `batch-149-255-256-257-258-2026-11-29`)

- [handqa-20261129-145426.mp4](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-149-255-256-257-258-2026-11-29/handqa-20261129-145426.mp4)
- Chapters: [chapters.txt](chapters.txt)

## Summary

1. Opened `plektra://setting/sym.pages` → **Edit Emoji Layer**.
2. Confirmed paged-layer navigation key `Q` (`‹`) stayed fixed/excluded from drag-swap as intended, while long-pressing and dragging non-navigation virtual keys swapped their mappings cleanly and normal tap still opened the picker.
3. Verified `sym_mappings_custom` persisted in `plektra_prefs.xml`.
