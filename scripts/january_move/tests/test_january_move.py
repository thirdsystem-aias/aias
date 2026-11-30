"""Offline tests for the January move scripts. No network: http() is replaced by a
function that fails the test if anything tries to call an API.

Run: python3 -m unittest discover -s scripts/january_move/tests
"""
import contextlib
import csv
import io
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
PKG = HERE.parent
sys.path.insert(0, str(PKG))

import jm_common  # noqa: E402
import osf_registration as osf  # noqa: E402
import zenodo_deposit as zen  # noqa: E402

MANIFEST = PKG / "examples" / "test_manifest.json"
STUDY_MAP = PKG / "study_map_2027.csv"
OPTIONS = ["Data does not yet exist. No part of the data ...",
           "Data exists but the authors cannot observe it yet. ...",
           "Analyses in this plan have been conducted already. ..."]


def no_network(*a, **k):
    raise AssertionError("network call attempted in a dry run")


def run(fn, argv):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = fn(argv)
    return rc, buf.getvalue()


class Base(unittest.TestCase):
    def setUp(self):
        self._z, self._o = zen.http, osf.http
        zen.http = osf.http = no_network
        self.m = json.loads(MANIFEST.read_text())

    def tearDown(self):
        zen.http, osf.http = self._z, self._o


class TestZenodoMetadata(Base):
    def test_links_registration(self):
        md = zen.build_metadata(self.m, today="2027-02-20")
        self.assertIn({"identifier": "10.17605/OSF.IO/EC6WH", "relation": "isSupplementTo",
                       "scheme": "doi"}, md["related_identifiers"])
        self.assertTrue(md["prereserve_doi"])
        self.assertEqual(md["publication_date"], "2027-02-20")
        self.assertEqual(md["creators"][0]["orcid"], "0009-0003-8968-9990")

    def test_paper_references_registration(self):
        self.m["zenodo"]["upload_type"] = "publication"
        md = zen.build_metadata(self.m)
        self.assertEqual(md["related_identifiers"][0]["relation"], "references")
        self.assertEqual(md["publication_type"], "workingpaper")

    def test_registration_required(self):
        del self.m["registration_doi"]
        with self.assertRaises(ValueError):
            zen.build_metadata(self.m)
        self.m["allow_no_registration"] = True
        self.m["ec6wh_path"] = "v45/"
        md = zen.build_metadata(self.m)
        self.assertEqual(md["related_identifiers"][0]["identifier"], jm_common.EC6WH_DOI)

    def test_bad_upload_type(self):
        self.m["zenodo"]["upload_type"] = "thesis"
        with self.assertRaises(ValueError):
            zen.build_metadata(self.m)

    def test_check_metadata(self):
        md = zen.build_metadata(self.m)
        stored = dict(md, license={"id": "cc-by-4.0"})
        self.assertEqual(zen.check_metadata(stored, md), [])
        stored["related_identifiers"] = []
        self.assertTrue(any("related identifier" in p for p in zen.check_metadata(stored, md)))

    def test_file_plan_hashes(self):
        f = zen.file_plan(self.m, MANIFEST.parent)[0]
        self.assertEqual(f["name"], "test_payload.txt")
        self.assertEqual(len(f["md5"]), 32)


class TestZenodoDryRun(Base):
    def test_plan_and_create_default_are_dry(self):
        for cmd in ("plan", "create"):
            rc, out = run(zen.main, [cmd, "--manifest", str(MANIFEST)])
            self.assertEqual(rc, 0)
            self.assertIn("DRY RUN", out)

    def test_delete_default_is_dry(self):
        rc, out = run(zen.main, ["delete-draft", "--id", "1"])
        self.assertEqual(rc, 0)
        self.assertIn("DRY RUN", out)

    def test_publish_refused_without_confirmation(self):
        for argv in (["publish", "--id", "5"], ["publish", "--id", "5", "--execute"],
                     ["publish", "--id", "5", "--execute", "--confirm-publish", "6"]):
            rc, out = run(zen.main, argv)
            self.assertEqual(rc, zen.EXIT_REFUSED)
            self.assertIn("REFUSED", out)


class TestOsf(Base):
    def test_draft_payload_projectless(self):
        p = osf.draft_payload(self.m, "SID", "LIC")["data"]
        self.assertNotIn("branched_from", p["relationships"])
        self.assertEqual(p["relationships"]["provider"]["data"]["id"], "osf")
        self.assertEqual(p["relationships"]["license"]["data"]["id"], "LIC")

    def test_responses_carry_title_and_license(self):
        body = osf.responses_payload("D1", self.m, OPTIONS, None, "LIC")["data"]
        self.assertEqual(body["attributes"]["title"], self.m["title"])
        r = body["attributes"]["registration_responses"]
        self.assertTrue(r["432-4"].startswith("Data does not yet exist"))
        self.assertEqual(body["relationships"]["license"]["data"]["id"], "LIC")

    def test_pick_option_unique(self):
        with self.assertRaises(ValueError):
            osf.pick_option(OPTIONS, "Data")  # two options start with "Data"
        with self.assertRaises(ValueError):
            osf.pick_option(OPTIONS, "Nothing")
        self.assertTrue(osf.pick_option(OPTIONS, "Analyses").startswith("Analyses"))

    def test_submit_payload(self):
        a = osf.submit_payload("D")["data"]["attributes"]
        self.assertEqual(a["registration_choice"], "immediate")
        e = osf.submit_payload("D", "2027-06-01")["data"]["attributes"]
        self.assertEqual(e["registration_choice"], "embargo")

    def test_resource_payloads(self):
        c, f = osf.resource_payloads("abc12", "10.5281/zenodo.1", "data")
        self.assertEqual(c["data"]["relationships"]["registration"]["data"]["id"], "abc12")
        self.assertTrue(f["data"]["attributes"]["finalized"])
        with self.assertRaises(ValueError):
            osf.resource_payloads("abc12", "https://doi.org/10.5281/zenodo.1", "data")
        with self.assertRaises(ValueError):
            osf.resource_payloads("abc12", "10.5281/zenodo.1", "code")

    def test_dry_runs(self):
        for argv in (["plan", "--manifest", str(MANIFEST)],
                     ["create-draft", "--manifest", str(MANIFEST)],
                     ["delete-draft", "--id", "D"],
                     ["add-resource", "--registration", "abc12", "--doi", "10.5281/zenodo.1", "--type", "data"]):
            rc, out = run(osf.main, argv)
            self.assertEqual(rc, 0, argv)
            self.assertIn("DRY RUN", out)

    def test_submit_refused(self):
        rc, out = run(osf.main, ["submit", "--id", "D", "--execute"])
        self.assertEqual(rc, osf.EXIT_REFUSED)
        rc, out = run(osf.main, ["submit", "--id", "D", "--execute", "--confirm-public", "X"])
        self.assertEqual(rc, osf.EXIT_REFUSED)


class TestRedaction(unittest.TestCase):
    def test_token_never_printed(self):
        jm_common._SECRETS.append("sekrit-123456789")
        self.assertEqual(jm_common.redact("a sekrit-123456789 b"), "a <token> b")


class TestStudyMap(unittest.TestCase):
    ROUTES = {"ec6wh", "registries", "zenodo", "ec6wh+zenodo", "registries+zenodo", "check"}

    def test_rows(self):
        with STUDY_MAP.open(encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        self.assertGreater(len(rows), 15)
        ids = [r["item"] for r in rows]
        self.assertEqual(len(ids), len(set(ids)), "duplicate items")
        for r in rows:
            for k in ("prereg_goes_to", "outputs_go_to"):
                self.assertIn(r[k], self.ROUTES | {"none", "n/a"}, (r["item"], k, r[k]))
            if r["outputs_go_to"].endswith("zenodo"):
                self.assertTrue(r["zenodo_links_to"], r["item"])


if __name__ == "__main__":
    unittest.main()
