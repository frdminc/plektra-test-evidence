#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -lt 3 ]; then
  echo "Usage: $0 <release-tag> <release-title> <asset-path> [more-assets...]" >&2
  echo "Example: $0 pr-234-2026-11-26 'PR #234 Titan 2 Elite QA' ~/handqa-recordings/pr234_batch1_baseline-final.mp4" >&2
  exit 2
fi

REPO="frdminc/plektra-test-evidence"
TAG="$1"
TITLE="$2"
shift 2

for f in "$@"; do
  if [ ! -f "$f" ]; then
    echo "error: file not found: $f" >&2
    exit 1
  fi
done

if gh release view "$TAG" -R "$REPO" >/dev/null 2>&1; then
  gh release upload "$TAG" "$@" -R "$REPO" --clobber
else
  gh release create "$TAG" "$@" -R "$REPO" --title "$TITLE" --notes "QA recording assets for $TITLE."
fi

gh release view "$TAG" -R "$REPO" --json assets -q '.assets[] | "- [" + .name + "](" + .url + ")"'
