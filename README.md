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
