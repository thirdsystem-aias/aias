"""Shared helpers for the January move scripts (OSF Registries + Zenodo).

Standard library only. Tokens come from the environment (OSF_TOKEN, ZENODO_TOKEN,
ZENODO_SANDBOX_TOKEN) or, on macOS, from the keychain item of the same name.
Tokens are never printed: every message passes through redact().
"""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

CREATOR = {
    "name": "González Castro, Pablo Ulpiano",
    "affiliation": "Third System; School of Visual Arts, MPS Branding Program",
    "orcid": "0009-0003-8968-9990",
}
EC6WH_DOI = "10.17605/OSF.IO/EC6WH"
FIRST_REGISTRIES_DAY = "2027-01-01"   # new pre-registrations -> OSF Registries
EC6WH_READ_ONLY_FROM = "2027-02-19"   # ec6wh read-only; outputs -> Zenodo

_SECRETS: list[str] = []


def get_token(name: str, keychain: bool = True) -> str | None:
    tok = os.environ.get(name) or None
    if not tok and keychain and sys.platform == "darwin":
        try:
            tok = subprocess.run(
                ["security", "find-generic-password", "-s", name, "-w"],
                capture_output=True, text=True, timeout=10,
            ).stdout.strip() or None
        except Exception:
            tok = None
    if tok:
        _SECRETS.append(tok)
    return tok


def redact(text: str) -> str:
    for s in _SECRETS:
        if s:
            text = text.replace(s, "<token>")
    return text


def say(*parts) -> None:
    print(redact(" ".join(str(p) for p in parts)), flush=True)


def dump(obj) -> str:
    return redact(json.dumps(obj, indent=2, ensure_ascii=False, sort_keys=True))


class HttpResult:
    def __init__(self, status: int, body: bytes, headers: dict):
        self.status = status
        self.body = body
        self.headers = headers

    def json(self):
        return json.loads(self.body.decode("utf-8")) if self.body else None

    def short(self, n: int = 300) -> str:
        return redact(self.body[:n].decode("utf-8", "replace"))


def http(method: str, url: str, token: str, *, json_body=None, data: bytes | None = None,
         content_type: str | None = None, accept: str = "application/json",
         timeout: int = 40) -> HttpResult:
    headers = {"Authorization": "Bearer " + token, "Accept": accept,
               "User-Agent": "aias-january-move/1.0"}
    if json_body is not None:
        data = json.dumps(json_body).encode("utf-8")
        content_type = content_type or "application/json"
    if content_type:
        headers["Content-Type"] = content_type
    req = urllib.request.Request(url, data=data, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return HttpResult(r.status, r.read(), dict(r.headers))
    except urllib.error.HTTPError as e:
        return HttpResult(e.code, e.read(), dict(e.headers or {}))


def md5_of(path: Path) -> str:
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_manifest(path: str | Path) -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def write_receipt(path: str | Path | None, obj: dict) -> None:
    if not path:
        return
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(dump(obj) + "\n", encoding="utf-8")
    say("receipt:", path)
