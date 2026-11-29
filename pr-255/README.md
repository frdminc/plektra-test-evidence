# PR #255 — Toggle for email shortcuts in variation bar (Issue #198)

- Upstream PR: https://github.com/pkb-rocks/plektra/pull/255
- Tested head: `38069e63` (in combined isolated QA candidate `006e57b9`, `rocks.pkb.plektra.qa`)
- Device: Unihertz Titan 2 Elite
- Harness: [handqa](https://github.com/frdminc/handqa)
- Date: 2026-11-29
- Verdict: **PASS**

## Summary

1. **Default ON (`email_variations_enabled` default `true`):** In `BenchActivity` `probe_email` (`TYPE_TEXT_VARIATION_EMAIL_ADDRESS`), variation bar displayed email shortcuts and produced `a@b` cleanly (`match`).
2. **Toggled OFF (`plektra://setting/variations.email_shortcuts`):** Flipped **Email shortcuts in variation bar** OFF under *More Customization → Customize Variations*; verified `<boolean name="email_variations_enabled" value="false" />` persisted, email shortcuts disappeared in `probe_email`, and typing `email off` passed (`match`).
