#!/usr/bin/env python3
"""Upload QA MP4 recordings to YouTube (unlisted by default) with chapter timestamps.

Uses YouTube Data API v3 with a dedicated minimal-scope OAuth token
(`https://www.googleapis.com/auth/youtube.upload`), keeping Hermes's Google
Workspace token untouched.

Usage:
  # One-time OAuth setup (uses ~/.hermes/google_client_secret.json by default):
  upload-youtube.py --auth-url
  upload-youtube.py --auth-code "<code or full http://localhost:1/?... redirect URL>"
  upload-youtube.py --check

  # Upload a recording:
  upload-youtube.py \
    --file /path/to/recording.mp4 \
    --title "Plektra PR #234 — Titan 2 Elite QA" \
    --description "Synthetic handqa recording for https://github.com/pkb-rocks/plektra/pull/234" \
    --chapters-file /path/to/chapters.txt \
    --privacy unlisted
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from urllib.parse import parse_qs, urlparse

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
REDIRECT_URI = "http://localhost:1"

DEFAULT_CLIENT_SECRET = Path(
    os.environ.get("YOUTUBE_CLIENT_SECRET", os.path.expanduser("~/.hermes/google_client_secret.json"))
)
DEFAULT_TOKEN_PATH = Path(
    os.environ.get("YOUTUBE_UPLOAD_TOKEN", os.path.expanduser("~/.config/plektra-djbclark/youtube_upload_token.json"))
)
DEFAULT_PENDING_PATH = DEFAULT_TOKEN_PATH.with_name("youtube_oauth_pending.json")


def _write_private_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    fd = os.open(str(tmp), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(payload, fh, indent=2)
            fh.write("\n")
    except Exception:
        tmp.unlink(missing_ok=True)
        raise
    os.replace(tmp, path)


def _extract_code_and_state(code_or_url: str) -> tuple[str, str | None]:
    raw = code_or_url.strip()
    if not raw.startswith("http"):
        return raw, None
    parsed = urlparse(raw)
    params = parse_qs(parsed.query)
    if "code" not in params:
        raise SystemExit("ERROR: No 'code' parameter found in pasted URL.")
    return params["code"][0], params.get("state", [None])[0]


def cmd_auth_url(client_secret: Path, pending_path: Path) -> None:
    if not client_secret.exists():
        raise SystemExit(f"ERROR: Client secret not found: {client_secret}")
    from google_auth_oauthlib.flow import Flow

    flow = Flow.from_client_secrets_file(
        str(client_secret),
        scopes=SCOPES,
        redirect_uri=REDIRECT_URI,
        autogenerate_code_verifier=True,
    )
    auth_url, state = flow.authorization_url(
        access_type="offline",
        prompt="consent",
        include_granted_scopes="false",
    )
    _write_private_json(
        pending_path,
        {
            "state": state,
            "code_verifier": flow.code_verifier,
            "redirect_uri": REDIRECT_URI,
            "client_secret": str(client_secret),
        },
    )
    print(auth_url)


def cmd_auth_code(code_or_url: str, client_secret: Path, token_path: Path, pending_path: Path) -> None:
    if not pending_path.exists():
        raise SystemExit("ERROR: No pending OAuth state found. Run --auth-url first.")
    pending = json.loads(pending_path.read_text(encoding="utf-8"))
    code, returned_state = _extract_code_and_state(code_or_url)
    if returned_state and returned_state != pending.get("state"):
        raise SystemExit("ERROR: OAuth state mismatch. Run --auth-url again.")

    from google_auth_oauthlib.flow import Flow

    secret_file = Path(pending.get("client_secret") or client_secret)
    flow = Flow.from_client_secrets_file(
        str(secret_file),
        scopes=SCOPES,
        redirect_uri=pending.get("redirect_uri", REDIRECT_URI),
        state=pending["state"],
        code_verifier=pending["code_verifier"],
    )
    flow.fetch_token(code=code)
    creds = flow.credentials
    payload = json.loads(creds.to_json())
    payload.setdefault("type", "authorized_user")
    payload["scopes"] = list(creds.granted_scopes or SCOPES)
    _write_private_json(token_path, payload)
    pending_path.unlink(missing_ok=True)
    print(f"OK: Saved YouTube upload token to {token_path} (scopes={payload['scopes']})")


def _load_credentials(token_path: Path):
    if not token_path.exists():
        raise SystemExit(f"NOT_AUTHENTICATED: No token at {token_path}. Run --auth-url first.")
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials

    creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)
    if creds.expired and creds.refresh_token:
        creds.refresh(Request())
        payload = json.loads(creds.to_json())
        payload.setdefault("type", "authorized_user")
        _write_private_json(token_path, payload)
    if not creds.valid:
        raise SystemExit("TOKEN_INVALID: Re-run --auth-url and --auth-code.")
    return creds


def cmd_check(token_path: Path) -> None:
    creds = _load_credentials(token_path)
    print(f"OK: Valid YouTube upload token at {token_path} (scopes={list(creds.scopes or [])})")


def _build_description(base: str, chapters_file: Path | None) -> str:
    parts: list[str] = []
    if base.strip():
        parts.append(base.strip())
    if chapters_file is not None:
        if not chapters_file.exists():
            raise SystemExit(f"ERROR: Chapters file not found: {chapters_file}")
        chapters = chapters_file.read_text(encoding="utf-8").strip()
        if chapters:
            parts.append("Chapters:\n" + chapters)
    return "\n\n".join(parts)


def cmd_upload(args: argparse.Namespace) -> None:
    video_path = Path(args.file).expanduser().resolve()
    if not video_path.exists():
        raise SystemExit(f"ERROR: Video file not found: {video_path}")

    creds = _load_credentials(args.token)
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload

    description = _build_description(args.description, Path(args.chapters_file) if args.chapters_file else None)
    tags = [t.strip() for t in args.tags.split(",") if t.strip()]

    body = {
        "snippet": {
            "title": args.title,
            "description": description,
            "categoryId": args.category_id,
            **({"tags": tags} if tags else {}),
        },
        "status": {
            "privacyStatus": args.privacy,
            "selfDeclaredMadeForKids": False,
        },
    }

    youtube = build("youtube", "v3", credentials=creds)
    media = MediaFileUpload(str(video_path), mimetype="video/mp4", chunksize=4 * 1024 * 1024, resumable=True)
    request = youtube.videos().insert(part="snippet,status", body=body, media_body=media)

    response = None
    while response is None:
        status, response = request.next_chunk()
        if status is not None:
            print(f"Uploading... {int(status.progress() * 100)}%", file=sys.stderr)

    video_id = response["id"]
    actual_privacy = response.get("status", {}).get("privacyStatus")
    upload_status = response.get("status", {}).get("uploadStatus")
    url = f"https://youtu.be/{video_id}"
    thumb = f"https://img.youtube.com/vi/{video_id}/hqdefault.jpg"
    result = {
        "id": video_id,
        "url": url,
        "privacyStatus": actual_privacy,
        "uploadStatus": upload_status,
        "markdown": f"[![{args.title}]({thumb})]({url})",
    }
    print(json.dumps(result, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser(description="Upload QA videos to YouTube via Data API v3")
    parser.add_argument("--client-secret", type=Path, default=DEFAULT_CLIENT_SECRET)
    parser.add_argument("--token", type=Path, default=DEFAULT_TOKEN_PATH)
    parser.add_argument("--pending", type=Path, default=DEFAULT_PENDING_PATH)

    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--auth-url", action="store_true", help="Print OAuth consent URL")
    mode.add_argument("--auth-code", metavar="CODE_OR_URL", help="Exchange auth code/URL for token")
    mode.add_argument("--check", action="store_true", help="Verify saved token")
    mode.add_argument("--file", metavar="MP4", help="Video file to upload")

    parser.add_argument("--title", default="", help="YouTube video title (required with --file)")
    parser.add_argument("--description", default="", help="Video description")
    parser.add_argument("--chapters-file", default="", help="Optional handqa .chapters.txt path")
    parser.add_argument("--privacy", choices=["unlisted", "public", "private"], default="unlisted")
    parser.add_argument("--category-id", default="28", help="YouTube category ID (28 = Science & Technology)")
    parser.add_argument("--tags", default="plektra,android,qa", help="Comma-separated tags")

    args = parser.parse_args()
    if args.auth_url:
        cmd_auth_url(args.client_secret, args.pending)
    elif args.auth_code:
        cmd_auth_code(args.auth_code, args.client_secret, args.token, args.pending)
    elif args.check:
        cmd_check(args.token)
    elif args.file:
        if not args.title.strip():
            raise SystemExit("ERROR: --title is required when uploading a file.")
        cmd_upload(args)


if __name__ == "__main__":
    main()
