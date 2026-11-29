# PR #258 — Make physical-keyboard multi-tap timeout configurable (Issue #182)

- Upstream PR: https://github.com/pkb-rocks/plektra/pull/258
- Tested head: `5ff87539` (in combined isolated QA candidate `006e57b9`, `rocks.pkb.plektra.qa`)
- Device: Unihertz Titan 2 Elite
- Harness: [handqa](https://github.com/frdminc/handqa)
- Date: 2026-11-29
- Verdict: **PASS**

## Watch Online (Unlisted YouTube, with Chapters)

[![Plektra PR #258 (240ms Multi-tap) — Titan 2 Elite QA](https://img.youtube.com/vi/CkXyeRNrWbU/hqdefault.jpg)](https://youtu.be/CkXyeRNrWbU)

- Watch: https://youtu.be/CkXyeRNrWbU

## Recordings (GitHub Release `batch-149-255-256-257-258-2026-11-29`)

- [handqa-20261129-150108.mp4](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-149-255-256-257-258-2026-11-29/handqa-20261129-150108.mp4)
- Chapters: [chapters.txt](chapters.txt)

## Summary

1. Opened `plektra://setting/hardware.multi_tap_timeout` (*Keyboards & Devices → Built-in Keyboards → Key timing → Multi-tap timeout*): confirmed `400ms` default, slid to `240ms`, and verified `<long name="multi_tap_timeout_ms" value="240" />` persisted.
2. With `german_multitap_qwertz` active in `BenchActivity`, verified live `InputConnection` trace for `a a [pause] a` → `äa` (`PASS`):
   - Tap 1 (`A`): committed `a`.
   - Tap 2 (`A`, `+128 ms` < `240 ms`): deleted `a` and committed `ä` (cycled inside configured window).
   - Tap 3 (`A`, `+1421 ms` > `240 ms`): committed new `a` → `äa` (started new character outside window).
