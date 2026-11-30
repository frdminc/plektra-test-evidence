# PR #262 — Keep hidden input window on Unihertz when surfaces are blocked (Issue #228)

- Upstream PR: https://github.com/pkb-rocks/plektra/pull/262
- Upstream Issue: https://github.com/pkb-rocks/plektra/issues/228 (also referenced on [#248](https://github.com/pkb-rocks/plektra/issues/248))
- Tested head: `b09e9bf3` (in combined isolated QA candidate `55709899`, `rocks.pkb.plektra.qa`)
- Device: Unihertz Titan 2 Elite (Android 16, `persist.sys.space_key_gohome=1`)
- Harness: [handqa](https://github.com/frdminc/handqa)
- Date: 2026-11-29
- Verdict: **PASS**

## Watch Online (Unlisted YouTube, with Chapters)

[![Plektra Issue #228 (Hardware-Only Mode Spacebar Guard) — Titan 2 Elite QA](https://img.youtube.com/vi/R2PewoaONiw/hqdefault.jpg)](https://youtu.be/R2PewoaONiw)

- Watch: https://youtu.be/R2PewoaONiw (see T3–T5 starting at `2:00`)

## Recordings (GitHub Release `batch-154-228-2026-11-29`)

- [handqa-20261129-210250.mp4](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-154-228-2026-11-29/handqa-20261129-210250.mp4)
- Chapters: [chapters.txt](chapters.txt)

## Summary

1. Opened `plektra://setting/status_bar.hardware_only` and enabled **Hardware keyboard only**.
2. Focused `BenchActivity`: confirmed zero Plektra on-screen bar or caption UI and zero viewport resize.
3. Typed `hello world` with real physical `Space` (`keys: h e l l o ␣ w o r l d` → `hello world`, `PASS`): stayed cleanly in the editor instead of triggering Unihertz Space-as-Home to the launcher.
4. Typed `Sym` then `h` + `ok`: committed `:` + `ok` via hardware SYM mapping with zero visual SYM picker shown (`: ok` due to Plektra's built-in punctuation auto-space).
5. Disabled **Hardware keyboard only** and confirmed normal keyboard bar restoration.
