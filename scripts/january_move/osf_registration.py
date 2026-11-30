#!/usr/bin/env python3
"""OSF Registries for the January move: one registration per new pre-registration.

OSF has allowed no new projects or components since Nov 16, 2026, and no
registration made from a project, so each study is a project-less registration
(POST /v2/draft_registrations/ with provider "osf" and no branched_from). The
draft is private and deletable; submitting it makes a public, permanent record
with a DOI, so `submit` needs --execute and --confirm-public <draft id>.

Dry run is the default for every command (payloads printed, nothing sent).

  python3 osf_registration.py schema [--name "Open-Ended Registration"]   (read-only)
  python3 osf_registration.py plan        --manifest M.json
  python3 osf_registration.py create-draft --manifest M.json [--attach FILE] [--execute] [--receipt R]
  python3 osf_registration.py delete-draft --id DRAFT [--execute]
  python3 osf_registration.py submit      --id DRAFT [--embargo-until YYYY-MM-DD] --execute --confirm-public DRAFT
  python3 osf_registration.py add-resource --registration GUID --doi 10.5281/zenodo.N
                                           --type data|analytic_code|materials|papers|supplements [--execute]
"""
from __future__ import annotations

import argparse
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from jm_common import dump, get_token, http, load_manifest, say, sha256_of, write_receipt  # noqa: E402

API = "https://api.osf.io/v2"
FILES = "https://files.osf.io/v1"
JSONAPI = "application/vnd.api+json"
PROVIDER = "osf"
RESOURCE_TYPES = {"data", "analytic_code", "materials", "papers", "supplements"}
EXIT_DRY = 0
EXIT_REFUSED = 3

# Keys of "Open-Ended Registration" v4 (schema 6afb9b928dd335a001daa56c), read Nov 30, 2026.
OPEN_ENDED = {"summary": "432-2", "foreknowledge": "432-4", "files": "432-14"}


def draft_payload(m: dict, schema_id: str, license_id: str | None = None) -> dict:
    o = m.get("osf", {})
    attrs = {"title": m["title"], "description": o.get("description", m.get("abstract", "")),
             "category": o.get("category", "project"), "tags": list(o.get("tags", []))}
    rels = {"registration_schema": {"data": {"type": "registration-schemas", "id": schema_id}},
            "provider": {"data": {"type": "registration-providers", "id": PROVIDER}}}
    if license_id:
        rels["license"] = {"data": {"type": "licenses", "id": license_id}}
        attrs["node_license"] = {"year": o.get("license_year", m.get("year", "2027")),
                                 "copyright_holders": o.get("copyright_holders",
                                                            ["Pablo Ulpiano González Castro"])}
    return {"data": {"type": "draft_registrations", "attributes": attrs, "relationships": rels}}


def pick_option(options: list[str], prefix: str) -> str:
    hits = [x for x in options if x.startswith(prefix)]
    if len(hits) != 1:
        raise ValueError(f"foreknowledge prefix {prefix!r} matches {len(hits)} options")
    return hits[0]


def responses_payload(draft_id: str, m: dict, options: list[str], files: list[dict] | None = None,
                      license_id: str | None = None) -> dict:
    """PATCH body. OSF ignores attributes sent with the create POST of a project-less
    draft (seen Nov 30, 2026: title came back empty), so title, description, tags,
    license and responses all go here."""
    o = m.get("osf", {})
    resp = {OPEN_ENDED["summary"]: o["summary"],
            OPEN_ENDED["foreknowledge"]: pick_option(options, o["foreknowledge_prefix"])}
    if files:
        resp[OPEN_ENDED["files"]] = files
    base = draft_payload(m, "unused", license_id)["data"]
    attrs = dict(base["attributes"])
    attrs["registration_responses"] = resp
    body = {"id": draft_id, "type": "draft_registrations", "attributes": attrs}
    if license_id:
        body["relationships"] = {"license": base["relationships"]["license"]}
    return {"data": body}


def submit_payload(draft_id: str, embargo_until: str | None = None) -> dict:
    attrs = {"draft_registration": draft_id,
             "registration_choice": "embargo" if embargo_until else "immediate"}
    if embargo_until:
        attrs["lift_embargo"] = embargo_until + "T00:00:00"
    return {"data": {"type": "registrations", "attributes": attrs}}


def resource_payloads(registration: str, doi: str, rtype: str, description: str = "") -> tuple[dict, dict]:
    if rtype not in RESOURCE_TYPES:
        raise ValueError(f"type {rtype!r} not one of {sorted(RESOURCE_TYPES)}")
    if not doi.startswith("10."):
        raise ValueError("resource pid must be a bare DOI (10.xxxx/...)")
    create = {"data": {"type": "resources", "relationships": {
        "registration": {"data": {"type": "registrations", "id": registration}}}}}
    finalize = {"data": {"type": "resources", "attributes": {
        "pid": doi, "resource_type": rtype, "description": description, "finalized": True}}}
    return create, finalize


# ---------- read-only lookups ----------

def get_json(url: str, tok: str):
    r = http("GET", url, tok, accept=JSONAPI)
    if r.status != 200:
        raise SystemExit(f"GET {url} -> {r.status} {r.short()}")
    return r.json()


def find_schema(tok: str, name: str) -> str:
    d = get_json(f"{API}/providers/registrations/{PROVIDER}/schemas/?page[size]=100", tok)
    hits = [x["id"] for x in d["data"] if x["attributes"]["name"] == name and x["attributes"].get("active")]
    if len(hits) != 1:
        raise SystemExit(f"schema {name!r}: {len(hits)} active matches")
    return hits[0]


def schema_options(tok: str, schema_id: str, key: str) -> list[str]:
    d = get_json(f"{API}/schemas/registrations/{schema_id}/schema_blocks/?page[size]=200", tok)
    blocks = [x["attributes"] for x in d["data"]]
    group = next(b["schema_block_group_key"] for b in blocks if b.get("registration_response_key") == key)
    return [b["display_text"] for b in blocks
            if b["block_type"] == "select-input-option" and b["schema_block_group_key"] == group]


def find_license(tok: str, name: str | None) -> str | None:
    if not name:
        return None
    d = get_json(f"{API}/providers/registrations/{PROVIDER}/licenses/?page[size]=100", tok)
    hits = [x["id"] for x in d["data"] if x["attributes"]["name"] == name]
    return hits[0] if hits else None


def _tok() -> str:
    t = get_token("OSF_TOKEN", keychain=False)
    if not t:
        raise SystemExit("OSF_TOKEN not set")
    return t


# ---------- commands ----------

def cmd_schema(a) -> int:
    tok = _tok()
    sid = find_schema(tok, a.name)
    d = get_json(f"{API}/schemas/registrations/{sid}/schema_blocks/?page[size]=200", tok)
    say("schema", a.name, sid)
    for x in d["data"]:
        b = x["attributes"]
        say(f"  {b['block_type']:<22} {b.get('registration_response_key') or '':<8} "
            f"req={b.get('required')}  {(b.get('display_text') or '')[:90]}")
    return 0


def cmd_plan(a, m) -> int:
    say("DRY RUN (nothing sent).")
    say("1) POST", API + "/draft_registrations/  (no project; provider osf)")
    say(dump(draft_payload(m, "<schema id of " + m.get("osf", {}).get("schema", "?") + ">",
                           "<license id>")))
    say("2) PATCH", API + "/draft_registrations/<draft>/  registration_responses:")
    o = m.get("osf", {})
    say(dump({OPEN_ENDED["summary"]: o.get("summary"),
              OPEN_ENDED["foreknowledge"]: "<option starting " + repr(o.get("foreknowledge_prefix")) + ">",
              OPEN_ENDED["files"]: "[<pre-registration PDF uploaded to the draft node>]"}))
    say("3) submit (PUBLIC, PERMANENT, by hand only):  POST", API + "/registrations/")
    say(dump(submit_payload("<draft>", o.get("embargo_until"))))
    say("4) after each Zenodo record is published:  POST", API + "/resources/ then PATCH:")
    c, f = resource_payloads("<registration guid>", "10.5281/zenodo.<N>", "data", "Data (Zenodo)")
    say(dump(c)); say(dump(f))
    return EXIT_DRY


def upload_to_draft_node(tok: str, node_id: str, path: Path, rec: dict) -> dict | None:
    url = (f"{FILES}/resources/{node_id}/providers/osfstorage/?kind=file&name="
           + urllib.parse.quote(path.name))
    r = http("PUT", url, tok, data=path.read_bytes(), content_type="application/octet-stream",
             timeout=300)
    rec["steps"].append({"step": "attach_upload", "status": r.status})
    say("attach upload:", r.status)
    if r.status not in (200, 201):
        say(r.short()); return None
    attr = r.json()["data"]["attributes"]
    want = sha256_of(path)
    got = attr.get("extra", {}).get("hashes", {}).get("sha256")
    say("attach sha256", "match" if got == want else f"MISMATCH {got}")
    fid = r.json()["data"]["id"].split("/")[-1]
    return {"file_id": fid, "file_name": path.name,
            "file_urls": {"html": f"https://osf.io/{node_id}/files/osfstorage/{fid}",
                          "download": f"https://osf.io/download/{fid}/"},
            "file_hashes": {"sha256": want}}


def cmd_create(a, m) -> int:
    if not a.execute:
        return cmd_plan(a, m)
    tok = _tok()
    o = m["osf"]
    sid = find_schema(tok, o.get("schema", "Open-Ended Registration"))
    lic = find_license(tok, o.get("license"))
    rec = {"schema_id": sid, "license_id": lic, "steps": []}
    r = http("POST", API + "/draft_registrations/", tok, json_body=draft_payload(m, sid, lic),
             content_type=JSONAPI, accept=JSONAPI)
    rec["steps"].append({"step": "create", "status": r.status})
    say("create draft:", r.status)
    if r.status != 201:
        say(r.short()); write_receipt(a.receipt, rec); return 1
    d = r.json()["data"]
    did = d["id"]
    rec["draft_id"] = did
    node = d["relationships"].get("branched_from", {}).get("data", {}) or {}
    rec["draft_node"] = node.get("id")
    say("draft id:", did, "| branched_from:", node.get("type"), node.get("id"))
    files = None
    if a.attach and rec["draft_node"]:
        fobj = upload_to_draft_node(tok, rec["draft_node"], Path(a.attach), rec)
        files = [fobj] if fobj else None
    opts = schema_options(tok, sid, OPEN_ENDED["foreknowledge"])
    r = http("PATCH", f"{API}/draft_registrations/{did}/", tok,
             json_body=responses_payload(did, m, opts, files, lic), content_type=JSONAPI, accept=JSONAPI)
    rec["steps"].append({"step": "responses", "status": r.status})
    say("patch responses:", r.status)
    if r.status != 200:
        say(r.short())
    r = http("GET", f"{API}/draft_registrations/{did}/", tok, accept=JSONAPI)
    rec["steps"].append({"step": "verify", "status": r.status})
    if r.status == 200:
        at = r.json()["data"]["attributes"]
        resp = at.get("registration_responses", {})
        checks = {"title": at.get("title") == m["title"],
                  "summary": resp.get(OPEN_ENDED["summary"]) == o["summary"],
                  "foreknowledge": str(resp.get(OPEN_ENDED["foreknowledge"], "")).startswith(o["foreknowledge_prefix"]),
                  "files": (not files) or bool(resp.get(OPEN_ENDED["files"])),
                  "license": (not lic) or bool(at.get("node_license"))}
        rec.update({"checks": checks, "current_user_permissions": at.get("current_user_permissions"),
                    "registration_supplement": at.get("registration_supplement")})
        say("verify:", r.status, checks)
    write_receipt(a.receipt, rec)
    return 0 if r.status == 200 and all(rec.get("checks", {}).values()) else 1


def cmd_delete(a) -> int:
    url = f"{API}/draft_registrations/{a.id}/"
    if not a.execute:
        say("DRY RUN: would DELETE", url); return EXIT_DRY
    tok = _tok()
    # OSF keeps the draft's private draft node after the draft is deleted, and the API
    # refuses to delete that node (403, Nov 30, 2026), so empty its files first.
    removed = []
    r = http("GET", url, tok, accept=JSONAPI)
    if r.status == 200:
        node = (r.json()["data"]["relationships"].get("branched_from", {}).get("data") or {})
        if node.get("type") == "draft-nodes" or node.get("type") == "draft_nodes":
            fl = http("GET", f"{API}/draft_nodes/{node['id']}/files/osfstorage/", tok, accept=JSONAPI)
            for f in (fl.json() or {}).get("data", []) if fl.status == 200 else []:
                rd = http("DELETE", f["links"]["delete"], tok)
                removed.append({"name": f["attributes"]["name"], "status": rd.status})
                say("delete draft-node file", f["attributes"]["name"], rd.status)
    r = http("DELETE", url, tok, accept=JSONAPI)
    say("delete draft:", r.status)
    r2 = http("GET", url, tok, accept=JSONAPI)
    say("get after delete:", r2.status)
    write_receipt(a.receipt, {"draft_id": a.id, "delete_status": r.status, "get_after": r2.status,
                              "draft_node_files_removed": removed})
    return 0 if r.status == 204 and r2.status in (404, 410) else 1


def cmd_submit(a) -> int:
    body = submit_payload(a.id, a.embargo_until)
    if not a.execute or a.confirm_public != a.id:
        say("REFUSED (dry run): submitting creates a public, permanent registration with a DOI.")
        say("Would POST", API + "/registrations/"); say(dump(body))
        say("To submit: --execute --confirm-public", a.id)
        return EXIT_REFUSED if a.execute else EXIT_DRY
    tok = _tok()
    r = http("POST", API + "/registrations/", tok, json_body=body, content_type=JSONAPI, accept=JSONAPI)
    say("submit:", r.status)
    d = (r.json() or {}).get("data", {}) if r.status == 201 else {}
    say("registration:", d.get("id"))
    write_receipt(a.receipt, {"draft_id": a.id, "status": r.status, "registration": d.get("id")})
    return 0 if r.status == 201 else 1


def cmd_resource(a) -> int:
    create, fin = resource_payloads(a.registration, a.doi, a.type, a.description or "")
    if not a.execute:
        say("DRY RUN: POST", API + "/resources/"); say(dump(create))
        say("then PATCH", API + "/resources/<id>/"); say(dump(fin))
        return EXIT_DRY
    tok = _tok()
    r = http("POST", API + "/resources/", tok, json_body=create, content_type=JSONAPI, accept=JSONAPI)
    say("create resource:", r.status)
    if r.status != 201:
        say(r.short()); return 1
    rid = r.json()["data"]["id"]
    fin["data"]["id"] = rid
    r = http("PATCH", f"{API}/resources/{rid}/", tok, json_body=fin, content_type=JSONAPI, accept=JSONAPI)
    say("finalize resource:", r.status)
    write_receipt(a.receipt, {"resource": rid, "status": r.status})
    return 0 if r.status == 200 else 1


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=["schema", "plan", "create-draft", "delete-draft", "submit", "add-resource"])
    p.add_argument("--manifest")
    p.add_argument("--name", default="Open-Ended Registration")
    p.add_argument("--id")
    p.add_argument("--attach")
    p.add_argument("--execute", action="store_true", help="call the API (default: dry run)")
    p.add_argument("--confirm-public")
    p.add_argument("--embargo-until")
    p.add_argument("--registration")
    p.add_argument("--doi")
    p.add_argument("--type")
    p.add_argument("--description")
    p.add_argument("--receipt")
    a = p.parse_args(argv)
    if a.command == "schema":
        return cmd_schema(a)
    if a.command in ("delete-draft", "submit"):
        if not a.id:
            p.error("--id required")
        return cmd_delete(a) if a.command == "delete-draft" else cmd_submit(a)
    if a.command == "add-resource":
        if not (a.registration and a.doi and a.type):
            p.error("--registration, --doi and --type required")
        return cmd_resource(a)
    if not a.manifest:
        p.error("--manifest required")
    m = load_manifest(a.manifest)
    return cmd_plan(a, m) if a.command == "plan" else cmd_create(a, m)


if __name__ == "__main__":
    sys.exit(main())
