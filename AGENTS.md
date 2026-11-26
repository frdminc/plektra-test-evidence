# Notes for AI sessions in plektra-test-evidence

1. **Purpose:** Public QA evidence repository for [pkb-rocks/plektra](https://github.com/pkb-rocks/plektra) PRs and issues (following the `frdminc/barnowl-test-evidence` pattern).
2. **No videos in Git:** Never commit `.mp4`, `.mov`, or `.mkv` files to Git history. Always attach recordings as GitHub Release assets via `scripts/publish-video.sh` (or `gh release create` / `gh release upload`).
3. **Public privacy gate:** Because recordings capture the full phone screen and every keystroke, never upload any video or screenshot without explicit operator review/approval confirming it contains no private messages, notifications, home-screen apps/info, IPs, serials, or local paths.
4. **Conventions:** Keep one folder per PR (`pr-<N>/`) or issue (`issue-<N>/`) with `README.md`, sanitized logs, and PNG thumbnails; keep `CLAUDE.md` symlinked to `AGENTS.md`.
