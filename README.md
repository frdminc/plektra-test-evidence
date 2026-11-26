# Plektra PR & Issue Test Evidence

Device QA evidence, sanitized logs, screenshots, and video recordings produced with [handqa](https://github.com/frdminc/handqa) for [pkb-rocks/plektra](https://github.com/pkb-rocks/plektra) pull requests and issues.

## Layout

- `pr-<N>/` or `issue-<N>/`: Markdown QA report (`README.md`), sanitized logs, PNG screenshots/thumbnails, and `*.chapters.txt` files.
- **Videos (`.mp4`) are hosted as GitHub Release assets**, never committed to Git history (`.gitignore` excludes `*.mp4`, `*.mov`, `*.mkv`).
- Use `scripts/publish-video.sh <tag> <title> <file1> [file2 ...]` to upload one or more recordings via `gh release` and print direct asset URLs.

## Publishing Checklist

1. Confirm the recording shows only synthetic test text and contains no personal messages, credentials, IPs, device serials, or private home-screen/notification content.
2. Upload the `.mp4` (and optional `.chapters.txt`) as a Release asset on `frdminc/plektra-test-evidence`.
3. Add or update the corresponding `pr-<N>/README.md` (or `issue-<N>/README.md`) and table row below.

## Index

| Target | Head / Build | Verdict | Evidence |
|---|---|---|---|
| *(pending first upload)* | | | |
