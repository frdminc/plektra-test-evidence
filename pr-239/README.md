# PR #239 — Skip automatic punctuation spaces inside numbers and address/password fields

- Upstream PR: https://github.com/pkb-rocks/plektra/pull/239
- Tested head: `8aa09dad` (in combined QA candidate `93702d8e`, `rocks.pkb.plektra.qa`)
- Device: Unihertz Titan 2 Elite
- Harness: [handqa](https://github.com/frdminc/handqa)
- Date: 2026-11-26
- Verdict: **PASS (4/4 checks)**

## Watch Online (Unlisted YouTube, with Chapters)

[![Plektra PRs #239, #240, #243 — Titan 2 Elite QA (Batch 1)](https://img.youtube.com/vi/u8j5Rgiq7D8/hqdefault.jpg)](https://youtu.be/u8j5Rgiq7D8)

- Watch: https://youtu.be/u8j5Rgiq7D8 (Chapters 1–4 cover PR #239 from `0:00` to `1:34`)

## Recordings (GitHub Release `batch-239-240-243-2026-11-26`)

- [handqa-20261126-145706.mp4](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-239-240-243-2026-11-26/handqa-20261126-145706.mp4) — full recorded Batch 1 run with voice narration, key/touch overlay, and terminal panel
- [batch1_prs_238_239_240_243-final.mp4](https://github.com/frdminc/plektra-test-evidence/releases/download/batch-239-240-243-2026-11-26/batch1_prs_238_239_240_243-final.mp4) — passing-clips cut
- Chapters: [chapters.txt](chapters.txt)

## Summary

1. **Number decimal (`probe_body`):** typed `3.14 ` — no automatic space inserted after `.` inside `3.14`.
2. **Normal prose (`probe_body`):** typed `hi.ok` with no manual space — automatic punctuation space inserted (`hi. Ok`).
3. **Email field (`probe_email`):** typed `a.b@c.com` — no automatic space inserted after `.`.
4. **URL field (`probe_url`):** typed `pkb.rocks/a` — no automatic space inserted after `.`.

*(Batch 1 also verified PR #240 Backspace undo preserving trailing space and period in `InputConnection` traces — `deleteSurroundingText(4, 0)` + `commitText("teh ")` and `commitText("teh.")` — and PR #243 Smart Alt switching off after `(` to produce `(hi`.)*
