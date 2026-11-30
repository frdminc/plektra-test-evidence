# Plektra PR & Issue Test Evidence

Device QA evidence, sanitized logs, screenshots, and video recordings produced with [handqa](https://github.com/frdminc/handqa) for [pkb-rocks/plektra](https://github.com/pkb-rocks/plektra) pull requests and issues.

## Layout

- `pr-<N>/` or `issue-<N>/`: Markdown QA report (`README.md`), sanitized logs, PNG screenshots/thumbnails, and `*.chapters.txt` files.
- **Videos (`.mp4`) are archived as GitHub Release assets** (never committed to Git history; `.gitignore` excludes `*.mp4`, `*.mov`, `*.mkv`) **and streamed inline via unlisted YouTube uploads** (with `handqa` `.chapters.txt` timelines).
- Use `scripts/publish-video.sh <tag> <title> <file1> [file2 ...]` to upload recordings to GitHub Releases, and `scripts/upload-youtube.py --file <mp4> --title <title> --chapters-file <chapters.txt> --privacy unlisted` (dedicated minimal-scope `youtube.upload` token) for inline streaming.

## Publishing Checklist

1. Confirm the recording shows only synthetic test text and contains no personal messages, credentials, IPs, device serials, or private home-screen/notification content.
2. Upload the `.mp4` (and optional `.chapters.txt`) as a Release asset on `frdminc/plektra-test-evidence`.
3. Add or update the corresponding `pr-<N>/README.md` (or `issue-<N>/README.md`) and table row below.

## Index

| Target | Head / Build | Verdict | Evidence |
|---|---|---|---|
| [PR #231](https://github.com/pkb-rocks/plektra/pull/231) | Candidate build (2026-11-26) | PASS (6/6; T5 auto-space OFF video) | [pr-231](pr-231/README.md) · [YouTube](https://youtu.be/LfRqcRkJ9Us) · [Release](https://github.com/frdminc/plektra-test-evidence/releases/tag/pr-231-2026-11-26) |
| [PR #234](https://github.com/pkb-rocks/plektra/pull/234) | `f2a747b2` | PASS (3/3 + atomic JSON check) | [pr-234](pr-234/README.md) · [YouTube](https://youtu.be/MgZV6y31YWo) · [Release](https://github.com/frdminc/plektra-test-evidence/releases/tag/pr-234-2026-11-26) |
| [PR #238](https://github.com/pkb-rocks/plektra/pull/238) | `8991198e` (`93702d8e`) | PASS (undo + re-apply `teh the ok`) | [pr-238](pr-238/README.md) · [YouTube](https://youtu.be/W2dE854NeGc) · [Release](https://github.com/frdminc/plektra-test-evidence/releases/tag/batch-238-240-242-243-2026-11-26) |
| [PR #239](https://github.com/pkb-rocks/plektra/pull/239) | `8aa09dad` (`93702d8e`) | PASS (4/4: decimal, prose, email, URL) | [pr-239](pr-239/README.md) · [YouTube](https://youtu.be/u8j5Rgiq7D8) · [Release](https://github.com/frdminc/plektra-test-evidence/releases/tag/batch-239-240-243-2026-11-26) |
| [PR #240](https://github.com/pkb-rocks/plektra/pull/240) | `ff218afa` (`93702d8e`) | PASS (space & period undo preserved) | [pr-240](pr-240/README.md) · [YouTube](https://youtu.be/W2dE854NeGc) · [Release](https://github.com/frdminc/plektra-test-evidence/releases/tag/batch-238-240-242-243-2026-11-26) |
| [PR #241](https://github.com/pkb-rocks/plektra/pull/241) | `8d72068e` (`93702d8e`) | PASS (suggestions-only, no forced caps/replace) | [pr-241](pr-241/README.md) · [YouTube](https://youtu.be/pPnZV45C9K0) · [Release](https://github.com/frdminc/plektra-test-evidence/releases/tag/pr-241-2026-11-26) |
| [PR #242](https://github.com/pkb-rocks/plektra/pull/242) | `d847bed1` (`93702d8e`) | PASS (`performEditorAction(search)` verified) | [pr-242](pr-242/README.md) · [YouTube](https://youtu.be/W2dE854NeGc) · [Release](https://github.com/frdminc/plektra-test-evidence/releases/tag/batch-238-240-242-243-2026-11-26) |
| [PR #243](https://github.com/pkb-rocks/plektra/pull/243) | `e8ac53b5` (`93702d8e`) | PASS (Smart Alt `(hi` + Smart Ctrl `hellox`) | [pr-243](pr-243/README.md) · [YouTube](https://youtu.be/W2dE854NeGc) · [Release](https://github.com/frdminc/plektra-test-evidence/releases/tag/batch-238-240-242-243-2026-11-26) |
| [PR #149](https://github.com/pkb-rocks/plektra/pull/149) | `714ee7dd` (`006e57b9`) | PASS (Terminal apps UI + Space-hold screen swipe) | [pr-149](pr-149/README.md) · [YouTube](https://youtu.be/NjaqhgCPY6Q) · [Release](https://github.com/frdminc/plektra-test-evidence/releases/tag/batch-149-255-256-257-258-2026-11-29) |
| [PR #255](https://github.com/pkb-rocks/plektra/pull/255) | `38069e63` (`006e57b9`) | PASS (email shortcuts ON `a@b` & OFF `email off`) | [pr-255](pr-255/README.md) |
| [PR #256](https://github.com/pkb-rocks/plektra/pull/256) | `cd05a99c` (`006e57b9`) | PASS (non-nav keys swap; paged `Q` stays fixed) | [pr-256](pr-256/README.md) · [YouTube](https://youtu.be/NjaqhgCPY6Q) · [Release](https://github.com/frdminc/plektra-test-evidence/releases/tag/batch-149-255-256-257-258-2026-11-29) |
| [PR #257](https://github.com/pkb-rocks/plektra/pull/257) | `346f75bf` (`006e57b9`) | PASS (high-contrast clipboard count pill) | [pr-257](pr-257/README.md) |
| [PR #258](https://github.com/pkb-rocks/plektra/pull/258) | `5ff87539` (`006e57b9`) | PASS (`400ms` default → `240ms` persisted; `+128ms`→`ä`, `+1421ms`→`äa`) | [pr-258](pr-258/README.md) · [YouTube](https://youtu.be/CkXyeRNrWbU) · [Release](https://github.com/frdminc/plektra-test-evidence/releases/tag/batch-149-255-256-257-258-2026-11-29) |
| [PR #261](https://github.com/pkb-rocks/plektra/pull/261) | `8cd74e74` (`55709899`) | PASS (bottom Shift LEDs visible above Android IME caption bar) | [pr-261](pr-261/README.md) · [YouTube](https://youtu.be/R2m5Kpz-q90) · [Release](https://github.com/frdminc/plektra-test-evidence/releases/tag/batch-154-228-2026-11-29) |
| [PR #262](https://github.com/pkb-rocks/plektra/pull/262) | `b09e9bf3` (`55709899`) | PASS (hardware-only mode: zero UI, `hello world` with physical Space, hardware `Sym+h`) | [pr-262](pr-262/README.md) · [YouTube](https://youtu.be/R2PewoaONiw) · [Release](https://github.com/frdminc/plektra-test-evidence/releases/tag/batch-154-228-2026-11-29) |
| [PR #117](https://github.com/pkb-rocks/plektra/pull/117) | `ad0a62c1` (`e50d0c32`) | PASS (keep-holding stepped E → 2 → e across two steps) | [pr-117](pr-117/README.md) · [YouTube](https://youtu.be/rzhWtMkr324?t=47) · [Release](https://github.com/frdminc/plektra-test-evidence/releases/tag/batch-7prs-2026-11-29) |
| [PR #215](https://github.com/pkb-rocks/plektra/pull/215) | `6753f7dd` (`e50d0c32`) | PASS (Shift+Space chord cleared one-shot → `' hi'`) | [pr-215](pr-215/README.md) · [YouTube](https://youtu.be/rzhWtMkr324) · [Release](https://github.com/frdminc/plektra-test-evidence/releases/tag/batch-7prs-2026-11-29) |
| [PR #216](https://github.com/pkb-rocks/plektra/pull/216) | `68049f00` (`e50d0c32`) | PASS (swiped suggestion rises and fades cleanly with `animator_duration_scale=1`) | [pr-216](pr-216/README.md) · [YouTube](https://youtu.be/rSK_BwwdIPo?t=34) · [Release](https://github.com/frdminc/plektra-test-evidence/releases/tag/batch-7prs-2026-11-29) |
| [PR #220](https://github.com/pkb-rocks/plektra/pull/220) | `de324a1f` (`e50d0c32`) | PASS (sentence-start suggestion capitalized `'The'` → `'The cat'`) | [pr-220](pr-220/README.md) · [YouTube](https://youtu.be/rzhWtMkr324?t=23) · [Release](https://github.com/frdminc/plektra-test-evidence/releases/tag/batch-7prs-2026-11-29) |
| [PR #233](https://github.com/pkb-rocks/plektra/pull/233) | `3eea53fa` (`e50d0c32`) | PASS (long-field `Ctrl+N` word nav and `Ctrl+U` word select across clipped text) | [pr-233](pr-233/README.md) · [YouTube](https://youtu.be/rSK_BwwdIPo) · [Release](https://github.com/frdminc/plektra-test-evidence/releases/tag/batch-7prs-2026-11-29) |
| [PR #251](https://github.com/pkb-rocks/plektra/pull/251) | `d1cbb5af` (`e50d0c32`) | PASS (emoji search grid kept scroll position after picking an emoji) | [pr-251](pr-251/README.md) · [YouTube](https://youtu.be/rSK_BwwdIPo?t=98) · [Release](https://github.com/frdminc/plektra-test-evidence/releases/tag/batch-7prs-2026-11-29) |
| [PR #254](https://github.com/pkb-rocks/plektra/pull/254) | `3cea7eb0` (`e50d0c32`) | PASS (password field emoji pick not added to Recents) | [pr-254](pr-254/README.md) · [YouTube](https://youtu.be/rSK_BwwdIPo?t=137) · [Release](https://github.com/frdminc/plektra-test-evidence/releases/tag/batch-7prs-2026-11-29) |
