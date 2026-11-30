#!/usr/bin/env python3
"""Zenodo deposits for the January move (data, code, papers, briefs, reports).

Dry run is the default for every command: payloads are printed and nothing is
sent. Add --execute to call the API. Publishing is irreversible (a published
record and its DOI cannot be deleted), so `publish` also needs
--confirm-publish <deposition id>. `delete-draft` refuses a deposition that was
ever published.

  python3 zenodo_deposit.py plan    --manifest M.json
  python3 zenodo_deposit.py create  --manifest M.json [--execute] [--receipt R.json]
  python3 zenodo_deposit.py verify  --id N --manifest M.json
  python3 zenodo_deposit.py delete-draft --id N [--execute]
  python3 zenodo_deposit.py publish --id N --execute --confirm-publish N
  (add --sandbox to use sandbox.zenodo.org with ZENODO_SANDBOX_TOKEN)

Each record carries a related identifier to its OSF registration (DOI), so the
record links to the registration; osf_registration.py add-resource then links
the registration back to the record's DOI.
"""
from __future__ import annotations

import argparse
import datetime as dt
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from jm_common import (CREATOR, EC6WH_DOI, dump, get_token, http, load_manifest,  # noqa: E402
                       md5_of, say, sha256_of, write_receipt)

PROD = "https://zenodo.org"
SANDBOX = "https://sandbox.zenodo.org"
UPLOAD_TYPES = {"dataset", "software", "publication", "poster", "presentation", "image",
                "video", "lesson", "physicalobject", "other"}
# relation of this record to its registration, by what the record holds
RELATION_BY_TYPE = {"dataset": "isSupplementTo", "software": "isSupplementTo",
                    "publication": "references", "other": "isSupplementTo"}
EXIT_DRY = 0
EXIT_REFUSED = 3


def base_url(sandbox: bool) -> str:
    return SANDBOX if sandbox else PROD


def build_metadata(m: dict, today: str | None = None) -> dict:
    """Zenodo legacy deposit metadata from a study manifest (pure function)."""
    z = m.get("zenodo", {})
    upload_type = z.get("upload_type", "dataset")
    if upload_type not in UPLOAD_TYPES:
        raise ValueError(f"upload_type {upload_type!r} not one of {sorted(UPLOAD_TYPES)}")
    if not m.get("title") or not m.get("description"):
        raise ValueError("manifest needs title and description")
    md = {
        "title": m["title"],
        "upload_type": upload_type,
        "description": m["description"],
        "creators": [dict(c) for c in m.get("creators", [CREATOR])],
        "access_right": z.get("access_right", "open"),
        "license": z.get("license", "cc-by-4.0"),
        "publication_date": z.get("publication_date") or today or dt.date.today().isoformat(),
        "keywords": list(m.get("keywords", [])),
        "prereserve_doi": True,
        "related_identifiers": [],
    }
    if upload_type == "publication":
        md["publication_type"] = z.get("publication_type", "workingpaper")
    if m.get("version"):
        md["version"] = m["version"]
    if z.get("communities"):
        md["communities"] = [{"identifier": c} for c in z["communities"]]
    rel = RELATION_BY_TYPE.get(upload_type, "isSupplementTo")
    reg_doi = m.get("registration_doi")
    if reg_doi:
        md["related_identifiers"].append({"identifier": reg_doi, "relation": rel,
                                          "scheme": "doi"})
    elif not m.get("allow_no_registration"):
        raise ValueError("registration_doi missing: every January-move record links to its "
                         "OSF registration (set allow_no_registration for ec6wh studies)")
    if m.get("ec6wh_path"):  # studies that started in ec6wh and continue on Zenodo
        md["related_identifiers"].append({"identifier": EC6WH_DOI, "relation": rel,
                                          "scheme": "doi"})
    for extra in z.get("related_identifiers", []):
        md["related_identifiers"].append(dict(extra))
    if z.get("notes"):
        md["notes"] = z["notes"]
    return md


def file_plan(m: dict, manifest_dir: Path) -> list[dict]:
    out = []
    for f in m.get("zenodo", {}).get("files", []):
        p = (manifest_dir / f).resolve() if not Path(f).is_absolute() else Path(f)
        if not p.is_file():
            raise FileNotFoundError(p)
        out.append({"path": str(p), "name": p.name, "bytes": p.stat().st_size,
                    "md5": md5_of(p), "sha256": sha256_of(p)})
    if not out:
        raise ValueError("manifest lists no files")
    return out


def check_metadata(got: dict, want: dict) -> list[str]:
    """Return mismatches between what Zenodo stored and what was sent."""
    problems = []
    for k in ("title", "upload_type", "access_right", "publication_date"):
        if got.get(k) != want.get(k):
            problems.append(f"{k}: sent {want.get(k)!r}, stored {got.get(k)!r}")
    lic = got.get("license")
    lic = lic.get("id") if isinstance(lic, dict) else lic
    if (lic or "").lower() != want["license"].lower():
        problems.append(f"license: sent {want['license']!r}, stored {lic!r}")
    sent = {(r["identifier"].lower(), r["relation"]) for r in want["related_identifiers"]}
    stored = {(r.get("identifier", "").lower(), r.get("relation"))
              for r in got.get("related_identifiers", [])}
    for miss in sorted(sent - stored):
        problems.append(f"related identifier missing: {miss}")
    orcids = {c.get("orcid") for c in got.get("creators", [])}
    for c in want["creators"]:
        if c.get("orcid") and c["orcid"] not in orcids:
            problems.append(f"creator ORCID missing: {c['orcid']}")
    return problems


def cmd_plan(a, m, mdir) -> int:
    md = build_metadata(m)
    files = file_plan(m, mdir)
    base = base_url(a.sandbox)
    say("DRY RUN (nothing sent). Target:", base)
    say("1) POST", base + "/api/deposit/depositions", "body {}")
    for f in files:
        say("2) PUT  <bucket>/" + urllib.parse.quote(f["name"]),
            f"({f['bytes']} B, md5 {f['md5']}, application/octet-stream)")
    say("3) PUT ", base + "/api/deposit/depositions/<id>", "body:")
    say(dump({"metadata": md}))
    say("4) GET  ", base + "/api/deposit/depositions/<id>", "-> check metadata and md5s")
    say("5) publish only by hand: publish --id <id> --execute --confirm-publish <id>")
    return EXIT_DRY


def _token(a) -> str:
    name = "ZENODO_SANDBOX_TOKEN" if a.sandbox else "ZENODO_TOKEN"
    tok = get_token(name)
    if not tok:
        raise SystemExit(f"{name} not set (env or keychain)")
    return tok


def cmd_create(a, m, mdir) -> int:
    if not a.execute:
        return cmd_plan(a, m, mdir)
    md = build_metadata(m)
    files = file_plan(m, mdir)
    tok, base = _token(a), base_url(a.sandbox)
    rec = {"base": base, "steps": [], "files": files, "metadata_sent": md}
    r = http("POST", base + "/api/deposit/depositions", tok, json_body={})
    rec["steps"].append({"step": "create", "status": r.status})
    say("create:", r.status)
    if r.status != 201:
        say(r.short()); write_receipt(a.receipt, rec); return 1
    dep = r.json()
    rec["id"] = dep["id"]
    bucket = dep["links"]["bucket"]
    say("draft id:", dep["id"], "state:", dep.get("state"), "submitted:", dep.get("submitted"))
    for f in files:
        with open(f["path"], "rb") as fh:
            r = http("PUT", bucket + "/" + urllib.parse.quote(f["name"]), tok, data=fh.read(),
                     content_type="application/octet-stream", timeout=300)
        got = (r.json() or {}).get("checksum", "") if r.status in (200, 201) else ""
        ok = got == "md5:" + f["md5"]
        rec["steps"].append({"step": "upload", "name": f["name"], "status": r.status,
                             "checksum": got, "md5_match": ok})
        say("upload", f["name"], r.status, "md5", "match" if ok else "MISMATCH " + got)
        if not ok:
            write_receipt(a.receipt, rec); return 1
    r = http("PUT", f"{base}/api/deposit/depositions/{dep['id']}", tok,
             json_body={"metadata": md})
    rec["steps"].append({"step": "metadata", "status": r.status})
    say("metadata:", r.status)
    if r.status != 200:
        say(r.short()); write_receipt(a.receipt, rec); return 1
    rc = verify(tok, base, dep["id"], md, files, rec)
    write_receipt(a.receipt, rec)
    return rc


def verify(tok, base, dep_id, md, files, rec) -> int:
    r = http("GET", f"{base}/api/deposit/depositions/{dep_id}", tok)
    rec["steps"].append({"step": "verify", "status": r.status})
    if r.status != 200:
        say("verify:", r.status, r.short()); return 1
    d = r.json()
    problems = check_metadata(d.get("metadata", {}), md)
    stored = {f["filename"]: f["checksum"] for f in d.get("files", [])}
    for f in files:
        if stored.get(f["name"]) != f["md5"]:
            problems.append(f"file {f['name']}: stored md5 {stored.get(f['name'])}")
    rec.update({"state": d.get("state"), "submitted": d.get("submitted"),
                "reserved_doi": d.get("metadata", {}).get("prereserve_doi", {}).get("doi"),
                "html": d.get("links", {}).get("html"), "problems": problems})
    say("verify: 200 state", d.get("state"), "submitted", d.get("submitted"),
        "reserved DOI", rec["reserved_doi"])
    for p in problems:
        say("  PROBLEM", p)
    say("verify:", "OK" if not problems else f"{len(problems)} problem(s)")
    return 0 if not problems else 1


def cmd_verify(a, m, mdir) -> int:
    tok, base = _token(a), base_url(a.sandbox)
    rec = {"steps": []}
    rc = verify(tok, base, a.id, build_metadata(m), file_plan(m, mdir), rec)
    write_receipt(a.receipt, rec)
    return rc


def cmd_delete(a) -> int:
    if not a.execute:
        say("DRY RUN: would GET then DELETE", base_url(a.sandbox) + f"/api/deposit/depositions/{a.id}",
            "(only if never published)")
        return EXIT_DRY
    tok, base = _token(a), base_url(a.sandbox)
    url = f"{base}/api/deposit/depositions/{a.id}"
    r = http("GET", url, tok)
    if r.status != 200:
        say("get:", r.status, r.short()); return 1
    d = r.json()
    if d.get("submitted") or d.get("state") == "done" or d.get("doi"):
        say("REFUSED: deposition", a.id, "was published; Zenodo keeps it. Nothing deleted.")
        return EXIT_REFUSED
    r = http("DELETE", url, tok)
    say("delete:", r.status)
    r2 = http("GET", url, tok)
    say("get after delete:", r2.status)
    write_receipt(a.receipt, {"id": a.id, "delete_status": r.status, "get_after": r2.status})
    return 0 if r.status in (201, 204) and r2.status in (404, 410) else 1


def cmd_publish(a) -> int:
    if not a.execute or str(a.confirm_publish) != str(a.id):
        say("REFUSED: publishing is irreversible. Needs --execute and --confirm-publish", a.id)
        return EXIT_REFUSED
    tok, base = _token(a), base_url(a.sandbox)
    r = http("POST", f"{base}/api/deposit/depositions/{a.id}/actions/publish", tok)
    say("publish:", r.status)
    d = r.json() if r.status == 202 else {}
    say("doi:", d.get("doi"), "record:", d.get("links", {}).get("record_html"))
    write_receipt(a.receipt, {"id": a.id, "publish_status": r.status, "doi": d.get("doi")})
    return 0 if r.status == 202 else 1


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=["plan", "create", "verify", "delete-draft", "publish"])
    p.add_argument("--manifest")
    p.add_argument("--id", type=int)
    p.add_argument("--execute", action="store_true", help="call the API (default: dry run)")
    p.add_argument("--confirm-publish")
    p.add_argument("--sandbox", action="store_true")
    p.add_argument("--receipt")
    a = p.parse_args(argv)
    if a.command in ("delete-draft", "publish"):
        if a.id is None:
            p.error("--id required")
        return cmd_delete(a) if a.command == "delete-draft" else cmd_publish(a)
    if not a.manifest:
        p.error("--manifest required")
    m = load_manifest(a.manifest)
    mdir = Path(a.manifest).resolve().parent
    if a.command == "verify":
        if a.id is None:
            p.error("--id required")
        return cmd_verify(a, m, mdir)
    return {"plan": cmd_plan, "create": cmd_create}[a.command](a, m, mdir)


if __name__ == "__main__":
    sys.exit(main())
