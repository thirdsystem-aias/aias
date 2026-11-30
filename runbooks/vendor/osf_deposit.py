#!/usr/bin/env python3
"""osf_deposit.py - one dependable command for an OSF deposit (project ec6wh).

    python3 osf_deposit.py LOCAL_DIR REMOTE_PATH [--dry-run] [--allow-new-versions]
                           [--receipt FILE] [--sums FILE]

Hash every local file (SHA-256), list REMOTE_PATH on OSF, plan (skip / upload /
new-version / other), upload only what is planned (one file at a time, retry with
backoff on 5xx, 429, timeouts and connection errors), re-list, verify every local
file by SHA-256, write a JSON receipt. Exit 0 only if every local file matches.

Never deletes anything on OSF. Never overwrites silently: a file that differs
remotely is uploaded (as a new OSF version) only with --allow-new-versions;
otherwise the run stops before any upload (exit 3).

Exit codes: 0 all local files match | 1 upload or verification failure |
2 usage / environment / OSF listing error | 3 stopped: differing remote files and
no --allow-new-versions | 4 lock held (another osf_deposit / osf_upload running).

Standard library only. Listing and hashing logic is a careful copy of
osf_verify_tree.py (which runs its main code at import, so cannot be imported).
"""
import argparse
import datetime
import hashlib
import http.client
import json
import os
import shlex
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import quote

VERSION = "1.0"
PROJECT = "ec6wh"
API_BASE = "https://api.osf.io/v2"
WB_BASE = "https://files.osf.io/v1"
SKIP_NAMES = {".DS_Store"}
BACKOFFS = (5, 15, 45)          # waits after attempt 1, 2, 3 -> 4 attempts per file
MAX_CONSECUTIVE_FAILED_FILES = 3
VERIFY_BACKOFFS = (5, 15)       # extra re-list rounds if hashes lag after upload
HERE = Path(__file__).resolve().parent
DEFAULT_LOCK = HERE / ".lock"
WATCHED_SCRIPTS = ("osf_deposit.py", "osf_upload.py")


class Transient(Exception):
    """5xx, 429, timeout, connection error: worth retrying."""


class Permanent(Exception):
    """Anything else that went wrong: do not retry."""


class LockError(Exception):
    pass


def utcnow():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


# --------------------------------------------------------------------------- HTTP

def http_call(method, url, token, data=None, headers=None, timeout=60):
    """Return (status, body). 5xx/429/network problems raise Transient."""
    h = {"User-Agent": "osf-deposit-tool"}
    if token:
        h["Authorization"] = "Bearer " + token
    h.update(headers or {})
    req = urllib.request.Request(url, data=data, method=method, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        body = e.read()
        e.close()
        if e.code >= 500 or e.code == 429:
            raise Transient("HTTP %d %r" % (e.code, body[:120]))
        return e.code, body
    except (urllib.error.URLError, OSError, http.client.HTTPException) as e:
        raise Transient("%s: %s" % (type(e).__name__, e))


def retry(fn, label, sleep, out):
    """Run fn with the standard backoff on Transient; re-raise after the last attempt."""
    for i in range(len(BACKOFFS) + 1):
        try:
            return fn()
        except Transient as e:
            if i == len(BACKOFFS):
                raise
            out("    [retry %s] %s; waiting %ds before attempt %d/%d"
                % (label, e, BACKOFFS[i], i + 2, len(BACKOFFS) + 1))
            sleep(BACKOFFS[i])


# --------------------------------------------------------------------------- OSF client

class OSFClient:
    """Listing via the OSF API (carries SHA-256), writes via WaterButler."""

    def __init__(self, token, project=PROJECT, api_base=API_BASE, wb_base=WB_BASE,
                 sleep=time.sleep, out=print):
        self.token = token
        self.root = "%s/nodes/%s/files/osfstorage/" % (api_base, project)
        self.wb = "%s/resources/%s/providers/osfstorage" % (wb_base, project)
        self.sleep, self.out = sleep, out
        self._folders = {}

    # -- read-only
    def _json(self, url):
        def go():
            st, body = http_call("GET", url, self.token)
            if st != 200:
                raise Permanent("GET %s -> HTTP %d" % (url, st))
            return json.loads(body)
        return retry(go, "list", self.sleep, self.out)

    def _list_all(self, url):
        out = []
        while url:
            d = self._json(url)
            out.extend(d.get("data", []))
            url = (d.get("links") or {}).get("next")
        return out

    @staticmethod
    def _child_url(entry):
        href = entry["relationships"]["files"]["links"]["related"]["href"]
        return href + ("&" if "?" in href else "?") + "page%5Bsize%5D=100"

    def _walk(self, url, prefix, acc):
        for e in self._list_all(url):
            a = e["attributes"]
            p = prefix + a["name"]
            if a["kind"] == "folder":
                self._walk(self._child_url(e), p + "/", acc)
            else:
                acc[p] = ((a.get("extra") or {}).get("hashes") or {}).get("sha256")

    def list_remote(self, remote_path):
        """-> (folder_found, {relative path: sha256 or None})."""
        url = self.root + "?page%5Bsize%5D=100"
        for part in [c for c in remote_path.split("/") if c]:
            hit = [e for e in self._list_all(url)
                   if e["attributes"]["name"] == part and e["attributes"]["kind"] == "folder"]
            if not hit:
                return False, {}
            url = self._child_url(hit[0])
        acc = {}
        self._walk(url, "", acc)
        return True, acc

    # -- writes (only reached when not --dry-run and something is planned)
    def _wb_list(self, wb_path):
        def go():
            st, body = http_call("GET", self.wb + wb_path, self.token, timeout=180)
            if st == 404:
                return {}
            if st != 200:
                raise Permanent("WB list %s -> HTTP %d" % (wb_path, st))
            return {i["attributes"]["name"]: i["attributes"] for i in json.loads(body).get("data", [])}
        return retry(go, "wb-list", self.sleep, self.out)

    def _ensure_folder(self, parent, name):
        key = (parent, name)
        if key in self._folders:
            return self._folders[key]
        ex = self._wb_list(parent).get(name)
        if ex:
            if ex["kind"] != "folder":
                raise Permanent("remote %s%s is a file, not a folder" % (parent, name))
            path = ex["path"]
        else:
            def go():
                return http_call("PUT", "%s%s?kind=folder&name=%s" % (self.wb, parent, quote(name)),
                                 self.token, timeout=180)
            st, body = retry(go, "mkdir " + name, self.sleep, self.out)
            if st in (200, 201):
                path = json.loads(body)["data"]["attributes"]["path"]
            elif st == 409:   # exists already (e.g. an earlier 504 had succeeded)
                ex = self._wb_list(parent).get(name)
                if not ex or ex["kind"] != "folder":
                    raise Permanent("mkdir %s: 409 and folder not found on re-list" % name)
                path = ex["path"]
            else:
                raise Permanent("mkdir %s -> HTTP %d %r" % (name, st, body[:120]))
        self._folders[key] = path
        return path

    def put_file(self, remote_path, rel, data, replace):
        """One upload attempt (no retry here). replace=False creates and refuses if the
        name exists; replace=True PUTs to the existing file (a new OSF version)."""
        comps = [c for c in remote_path.split("/") if c] + rel.split("/")
        parent = "/"
        for c in comps[:-1]:
            parent = self._ensure_folder(parent, c)
        name = comps[-1]
        ex = self._wb_list(parent).get(name)
        if replace:
            if not ex or ex["kind"] != "file":
                raise Permanent("expected an existing remote file for %s" % rel)
            url = self.wb + ex["path"]
        else:
            if ex:
                raise Permanent("%s already exists remotely (appeared after planning)" % rel)
            url = "%s%s?kind=file&name=%s" % (self.wb, parent, quote(name))
        st, body = http_call("PUT", url, self.token, data=data,
                             headers={"Content-Length": str(len(data))}, timeout=600)
        if st not in (200, 201):
            raise Permanent("PUT %s -> HTTP %d %r" % (rel, st, body[:160]))


# --------------------------------------------------------------------------- local side

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def scan_local(root):
    """-> sorted list of dicts {rel, path, sha256, size}. Skips only SKIP_NAMES."""
    files = []
    for dp, dns, fns in os.walk(root):
        dns[:] = sorted(d for d in dns if d not in SKIP_NAMES)
        for fn in fns:
            p = Path(dp) / fn
            if fn in SKIP_NAMES or not p.is_file():
                continue
            files.append({"rel": p.relative_to(root).as_posix(), "path": p,
                          "sha256": sha256_file(p), "size": p.stat().st_size})
    files.sort(key=lambda f: f["rel"])
    return files


def make_plan(files, remote):
    for f in files:
        r = remote.get(f["rel"], "MISSING")
        if r == "MISSING":
            f["planned"] = "upload"
        elif r == f["sha256"]:
            f["planned"] = "skip"
        else:
            f["planned"] = "new-version"
            f["note"] = "remote hash unavailable" if r is None else "remote sha256 differs"
    return sorted(set(remote) - {f["rel"] for f in files})


def verify(files, remote):
    counts = {"match": 0, "mismatch": 0, "missing": 0}
    for f in files:
        r = remote.get(f["rel"], "MISSING")
        f["verified"] = "missing" if r == "MISSING" else ("match" if r == f["sha256"] else "mismatch")
        counts[f["verified"]] += 1
    counts["other"] = len(set(remote) - {f["rel"] for f in files})
    return counts


# --------------------------------------------------------------------------- lock

def pid_command(pid):
    try:
        return subprocess.run(["ps", "-p", str(pid), "-o", "command="], capture_output=True,
                              text=True, timeout=10).stdout.strip()
    except Exception:
        return ""


def lock_holder_alive(pid):
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        pass
    cmd = pid_command(pid)
    return any(s in cmd for s in WATCHED_SCRIPTS)   # a reused pid is not our holder


def ps_text():
    return subprocess.run(["ps", "-axo", "pid=,command="], capture_output=True, text=True,
                          timeout=15).stdout


def other_runners(ps_output, own_pid):
    """PIDs running `python... osf_deposit.py|osf_upload.py` (argv-based, so a shell whose
    command line merely mentions the name does not count)."""
    found = []
    for line in ps_output.splitlines():
        line = line.strip()
        if not line:
            continue
        pid_s, _, cmd = line.partition(" ")
        try:
            pid = int(pid_s)
            toks = shlex.split(cmd)
        except ValueError:
            continue
        if pid == own_pid or not toks or not os.path.basename(toks[0]).lower().startswith("python"):
            continue
        script = next((t for t in toks[1:] if not t.startswith("-")), "")
        if os.path.basename(script) in WATCHED_SCRIPTS:
            found.append(pid)
    return found


def acquire_lock(path, ps_fn=ps_text):
    path = Path(path)
    others = other_runners(ps_fn(), os.getpid())
    if others:
        raise LockError("another osf_deposit/osf_upload process is running (pid %s)"
                        % ", ".join(map(str, others)))
    body = json.dumps({"pid": os.getpid(), "started_utc": utcnow(), "argv": sys.argv})
    for _ in range(3):
        try:
            fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
        except FileExistsError:
            try:
                info = json.loads(path.read_text())
                pid = int(info["pid"])
            except Exception:
                if time.time() - path.stat().st_mtime < 60:
                    raise LockError("lock file %s is unreadable and fresh; refusing" % path)
                info, pid = {"unreadable": True}, None
            if pid is not None and lock_holder_alive(pid):
                raise LockError("lock held by pid %d since %s" % (pid, info.get("started_utc")))
            print("stale lock (%s) removed" % json.dumps(info), file=sys.stderr)
            try:
                path.unlink()
            except FileNotFoundError:
                pass
            continue
        with os.fdopen(fd, "w") as f:
            f.write(body)
        return
    raise LockError("could not acquire lock %s" % path)


def release_lock(path):
    try:
        if json.loads(Path(path).read_text()).get("pid") == os.getpid():
            Path(path).unlink()
    except Exception:
        pass


# --------------------------------------------------------------------------- upload

def upload_one(client, remote_path, f, replace, sleep, out):
    """Upload one file with retry. Returns (ok, attempts, note_or_error)."""
    data = Path(f["path"]).read_bytes()
    if hashlib.sha256(data).hexdigest() != f["sha256"]:
        return False, 0, "local file changed after hashing; not uploaded"
    attempts = 0
    while True:
        attempts += 1
        try:
            client.put_file(remote_path, f["rel"], data, replace)
            return True, attempts, None
        except Permanent as e:
            return False, attempts, str(e)
        except Transient as e:
            if attempts > len(BACKOFFS):
                return False, attempts, "gave up after %d attempts: %s" % (attempts, e)
            out("    [retry upload %s] %s; waiting %ds before attempt %d/%d"
                % (f["rel"], e, BACKOFFS[attempts - 1], attempts + 1, len(BACKOFFS) + 1))
            sleep(BACKOFFS[attempts - 1])
            # The failed request may in fact have been stored (gateway timeouts do that).
            try:
                _, rem = client.list_remote(remote_path)
            except (Transient, Permanent):
                continue
            if f["rel"] in rem:
                if rem[f["rel"]] == f["sha256"]:
                    return True, attempts, "stored despite error; confirmed by sha256"
                replace = True   # our own partial upload is there; finish it as a version


def write_json(path, obj):
    path = Path(path)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(obj, indent=2) + "\n")
    os.replace(tmp, path)


# --------------------------------------------------------------------------- main flow

def run(argv, client=None, sleep=time.sleep, lock_path=None, ps_fn=ps_text, out=print):
    ap = argparse.ArgumentParser(prog="osf_deposit.py", description=__doc__.split("\n\n")[0])
    ap.add_argument("local_dir")
    ap.add_argument("remote_path")
    ap.add_argument("--dry-run", action="store_true", help="plan only; no OSF writes")
    ap.add_argument("--allow-new-versions", action="store_true",
                    help="upload files that differ remotely as new OSF versions")
    ap.add_argument("--receipt", help="receipt JSON path (default: <local_dir>.osf_receipt.json "
                                      "next to the staging folder; dry-run writes one only if given)")
    ap.add_argument("--sums", help="SHA256SUMS path (default: <local_dir>.SHA256SUMS next to the staging folder)")
    ap.add_argument("--version", action="version", version=VERSION)
    args = ap.parse_args(argv)

    local = Path(args.local_dir).expanduser().resolve()
    if not local.is_dir():
        out("error: not a directory: %s" % local)
        return 2
    remote_path = "/".join(c for c in args.remote_path.strip().split("/") if c)
    if not remote_path or ".." in remote_path.split("/"):
        out("error: REMOTE_PATH must be a non-empty path without '..'")
        return 2
    token = os.environ.get("OSF_TOKEN", "")
    if client is None:
        if not token and not args.dry_run:
            out("error: OSF_TOKEN is not set")
            return 2
        client = OSFClient(token, sleep=sleep, out=out)

    lock_path = Path(lock_path or os.environ.get("OSF_DEPOSIT_LOCK") or DEFAULT_LOCK)
    try:
        acquire_lock(lock_path, ps_fn)
    except LockError as e:
        out("refusing to run: %s" % e)
        return 4
    try:
        return _run_locked(args, local, remote_path, client, sleep, out)
    finally:
        release_lock(lock_path)


def _run_locked(args, local, remote_path, client, sleep, out):
    receipt_path = Path(args.receipt) if args.receipt else (
        None if args.dry_run else local.parent / (local.name + ".osf_receipt.json"))
    sums_path = Path(args.sums) if args.sums else local.parent / (local.name + ".SHA256SUMS")
    receipt = {"tool": "osf_deposit.py", "version": VERSION, "project": PROJECT,
               "local_dir": str(local), "remote_path": remote_path, "time_utc": utcnow(),
               "dry_run": args.dry_run, "allow_new_versions": args.allow_new_versions,
               "status": "started", "files": [], "other_remote": [], "verification": None,
               "exit_code": None}
    files = []

    def finish(code, status):
        receipt.update(status=status, exit_code=code, finished_utc=utcnow())
        receipt["files"] = [{k: f[k] for k in
                             ("rel", "sha256", "size", "planned", "action_taken", "attempts",
                              "verified", "note", "error") if f.get(k) is not None}
                            for f in files]
        if receipt_path:
            write_json(receipt_path, receipt)
            out("receipt: %s" % receipt_path)
        out("status: %s (exit %d)" % (status, code))
        return code

    out("hashing %s" % local)
    files = scan_local(local)
    if not files:
        out("error: no files under %s" % local)
        return finish(2, "no-local-files")
    sums_path.write_text("".join("%s  %s\n" % (f["sha256"], f["rel"]) for f in files))
    out("%d local files; SHA256SUMS: %s" % (len(files), sums_path))

    try:
        found, remote = client.list_remote(remote_path)
    except (Transient, Permanent) as e:
        out("error: could not list osf:/%s: %s" % (remote_path, e))
        return finish(2, "listing-failed")
    receipt["other_remote"] = make_plan(files, remote)
    other = receipt["other_remote"]
    n = {k: sum(f["planned"] == k for f in files) for k in ("skip", "upload", "new-version")}
    out("osf:/%s %s" % (remote_path, "found" if found else "does not exist yet (folders would be created)"))
    for f in files:
        out("  %-11s %s%s" % (f["planned"].upper(), f["rel"], "  (%s)" % f["note"] if f.get("note") else ""))
    for r in other:
        out("  %-11s %s  (remote only; never deleted)" % ("OTHER", r))
    out("plan: %d match (skip), %d upload, %d differ (new version), %d other remote"
        % (n["skip"], n["upload"], n["new-version"], len(other)))

    blocked = bool(n["new-version"]) and not args.allow_new_versions
    if blocked:
        out("%d file(s) differ remotely; rerun with --allow-new-versions to upload them as new versions"
            % n["new-version"])
    if args.dry_run:
        for f in files:
            f["action_taken"] = {"skip": "none (matches)", "upload": "planned-upload",
                                 "new-version": "would-block" if blocked else "planned-new-version"}[f["planned"]]
        out("dry run: nothing uploaded")
        return finish(3 if blocked else 0, "dry-run-blocked" if blocked else "dry-run")
    if blocked:
        for f in files:
            f["action_taken"] = {"skip": "none (matches)", "upload": "not-attempted",
                                 "new-version": "blocked-differs"}[f["planned"]]
        return finish(3, "blocked-differing-files")

    failed = []
    consecutive = 0
    for f in files:
        if f["planned"] == "skip":
            f["action_taken"] = "none (matches)"
            continue
        if consecutive >= MAX_CONSECUTIVE_FAILED_FILES:
            f["action_taken"] = "not-attempted"
            f["error"] = "aborted after %d consecutive failed files" % consecutive
            failed.append(f["rel"])
            continue
        out("uploading %s (%s)" % (f["rel"], f["planned"]))
        ok, attempts, err = upload_one(client, remote_path, f, f["planned"] == "new-version", sleep, out)
        f["attempts"] = attempts
        if ok:
            consecutive = 0
            f["action_taken"] = "uploaded-new-version" if f["planned"] == "new-version" else "uploaded-new"
            if err:
                f["note"] = err
        else:
            consecutive += 1
            f["action_taken"] = "failed"
            f["error"] = err
            failed.append(f["rel"])
            out("  FAILED %s: %s" % (f["rel"], err))

    counts = remote_after = None
    for i in range(len(VERIFY_BACKOFFS) + 1):
        try:
            _, remote_after = client.list_remote(remote_path)
        except (Transient, Permanent) as e:
            receipt["verification"] = {"error": "re-list failed: %s" % e, "failed_uploads": failed}
            out("error: %s" % receipt["verification"]["error"])
            return finish(1, "verification-failed")
        counts = verify(files, remote_after)
        if (counts["mismatch"] + counts["missing"] == 0 or i == len(VERIFY_BACKOFFS)
                or all(f["planned"] == "skip" for f in files)):
            break
        out("  verification not clean yet; re-listing in %ds" % VERIFY_BACKOFFS[i])
        sleep(VERIFY_BACKOFFS[i])
    receipt["other_remote"] = sorted(set(remote_after) - {f["rel"] for f in files})
    receipt["verification"] = dict(counts, local_files=len(files), failed_uploads=failed)
    out("verify: %d match, %d mismatch, %d missing, %d other remote"
        % (counts["match"], counts["mismatch"], counts["missing"], counts["other"]))
    for f in files:
        if f["verified"] != "match":
            out("  %s %s" % (f["verified"].upper(), f["rel"]))
    ok = counts["mismatch"] == 0 and counts["missing"] == 0 and not failed
    return finish(0 if ok else 1, "ok" if ok else "failed")


if __name__ == "__main__":
    sys.exit(run(sys.argv[1:]))
