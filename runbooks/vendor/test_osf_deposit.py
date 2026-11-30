"""Tests for osf_deposit.py against a fake OSF/WaterButler HTTP server on 127.0.0.1 (no network).
Run: python3 -m unittest -v test_osf_deposit"""
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
import osf_deposit as od

API = "/v2/nodes/ec6wh/files/osfstorage/"
WB = "/v1/resources/ec6wh/providers/osfstorage"


class Fake:
    def __init__(self):
        self.nodes = {"root": {"kind": "folder", "name": "", "parent": None}}
        self.n = 0
        self.log = []                 # (method, path-with-query)
        self.fail = {}                # file name -> list of statuses returned once each (then normal)
        self.always_fail = {}         # file name -> status, every time
        self.store_then_fail = set()  # file name -> stored, but 504 returned (first time only)
        self.corrupt = set()          # file name -> stored with an extra byte
        self.base = ""

    def new(self, kind, name, parent, data=None):
        self.n += 1
        i = "id%03d" % self.n
        self.nodes[i] = {"kind": kind, "name": name, "parent": parent, "data": data}
        return i

    def child(self, parent, name):
        for i, v in self.nodes.items():
            if v["parent"] == parent and v["name"] == name:
                return i

    def seed(self, path, data):
        parent = "root"
        parts = path.split("/")
        for p in parts[:-1]:
            parent = self.child(parent, p) or self.new("folder", p, parent)
        self.new("file", parts[-1], parent, data)

    def tree(self):
        out = {}
        def walk(pid, prefix):
            for i, v in self.nodes.items():
                if v["parent"] == pid:
                    if v["kind"] == "folder":
                        walk(i, prefix + v["name"] + "/")
                    else:
                        out[prefix + v["name"]] = v["data"]
        walk("root", "")
        return out

    def puts(self):
        return [p for m, p in self.log if m == "PUT"]


def make_handler(fk):
    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def send(self, code, obj=None):
            body = json.dumps(obj or {}).encode()
            self.send_response(code)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            fk.log.append(("GET", self.path))
            u = urlparse(self.path)
            if u.path.startswith(API):
                pid = u.path[len(API):].strip("/") or "root"
                items = []
                for i, v in fk.nodes.items():
                    if v["parent"] == pid:
                        a = {"name": v["name"], "kind": v["kind"]}
                        e = {"attributes": a}
                        if v["kind"] == "file":
                            a["extra"] = {"hashes": {"sha256": hashlib.sha256(v["data"]).hexdigest()}}
                        else:
                            e["relationships"] = {"files": {"links": {"related": {"href": fk.base + API + i + "/"}}}}
                        items.append(e)
                return self.send(200, {"data": items, "links": {"next": None}})
            if u.path.startswith(WB):
                pid = u.path[len(WB):].strip("/") or "root"
                if pid not in fk.nodes:
                    return self.send(404)
                items = [{"attributes": {"name": v["name"], "kind": v["kind"],
                                         "path": "/%s%s" % (i, "/" if v["kind"] == "folder" else "")}}
                         for i, v in fk.nodes.items() if v["parent"] == pid]
                return self.send(200, {"data": items})
            self.send(404)

        def do_PUT(self):
            fk.log.append(("PUT", self.path))
            u = urlparse(self.path)
            q = parse_qs(u.query)
            body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
            key = u.path[len(WB):].strip("/") or "root"
            if "name" in q:
                name, kind = q["name"][0], q["kind"][0]
                if fk.child(key, name):
                    return self.send(409)
                new_id = None
            else:
                name, kind = fk.nodes[key]["name"], "file"
            if name in fk.always_fail:
                return self.send(fk.always_fail[name])
            if fk.fail.get(name):
                return self.send(fk.fail[name].pop(0))
            if kind == "file" and name in fk.corrupt:
                body += b"x"
            if kind == "folder":
                i = fk.new("folder", name, key)
                return self.send(201, {"data": {"attributes": {"path": "/%s/" % i}}})
            if "name" in q:
                fk.new("file", name, key, body)
            else:
                fk.nodes[key]["data"] = body
            if name in fk.store_then_fail:
                fk.store_then_fail.discard(name)
                return self.send(504)
            self.send(201)
    return H


class Srv(ThreadingHTTPServer):
    def server_bind(self):   # skip HTTPServer's slow getfqdn() DNS lookup
        import socketserver
        socketserver.TCPServer.server_bind(self)
        self.server_name, self.server_port = "127.0.0.1", self.server_address[1]


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.fk = Fake()
        self.srv = Srv(("127.0.0.1", 0), make_handler(self.fk))
        self.fk.base = "http://127.0.0.1:%d" % self.srv.server_address[1]
        threading.Thread(target=lambda: self.srv.serve_forever(poll_interval=0.02), daemon=True).start()
        self.sleeps, self.lines = [], []
        self.client = od.OSFClient("tok", api_base=self.fk.base + "/v2", wb_base=self.fk.base + "/v1",
                                   sleep=self.sleeps.append, out=self.lines.append)
        self.local = self.tmp / "stage"
        self.lock = self.tmp / ".lock"

    def tearDown(self):
        self.srv.shutdown()
        self.srv.server_close()

    def mk(self, files):
        for rel, data in files.items():
            p = self.local / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)

    def deposit(self, *extra, remote="v/x", ps=lambda: ""):
        self.rc = od.run([str(self.local), remote, "--receipt", str(self.tmp / "r.json")] + list(extra),
                         client=self.client, sleep=self.sleeps.append, lock_path=self.lock,
                         ps_fn=ps, out=self.lines.append)
        rp = self.tmp / "r.json"
        self.receipt = json.loads(rp.read_text()) if rp.exists() else None
        return self.rc

    def action(self, rel):
        return next(f for f in self.receipt["files"] if f["rel"] == rel)


class TestDeposit(Base):
    def test_all_new_nested(self):
        self.mk({"a.txt": b"A", "sub/b.txt": b"B", "sub/deep/c.txt": b"C"})
        self.assertEqual(self.deposit(), 0)
        self.assertEqual(self.fk.tree(), {"v/x/a.txt": b"A", "v/x/sub/b.txt": b"B",
                                          "v/x/sub/deep/c.txt": b"C"})
        self.assertEqual(self.receipt["verification"]["match"], 3)
        self.assertEqual({f["action_taken"] for f in self.receipt["files"]}, {"uploaded-new"})
        sums = (self.tmp / "stage.SHA256SUMS").read_text()
        self.assertIn(hashlib.sha256(b"C").hexdigest() + "  sub/deep/c.txt", sums)
        self.assertEqual(self.sleeps, [])
        self.assertEqual(self.receipt["time_utc"][-6:], "+00:00")
        self.assertFalse(self.lock.exists())

    def test_some_present_skipped(self):
        self.mk({"a.txt": b"A", "b.txt": b"B", "n/c.txt": b"C"})
        self.fk.seed("v/x/a.txt", b"A")
        self.fk.seed("v/x/n/c.txt", b"C")
        self.assertEqual(self.deposit(), 0)
        puts = self.fk.puts()
        self.assertEqual(len(puts), 1)
        self.assertIn("name=b.txt", puts[0])
        self.assertEqual(self.action("a.txt")["action_taken"], "none (matches)")
        self.assertEqual(self.action("b.txt")["action_taken"], "uploaded-new")
        self.assertEqual(self.receipt["verification"]["match"], 3)

    def test_nothing_to_upload_makes_no_writes(self):
        self.mk({"a.txt": b"A"})
        self.fk.seed("v/x/a.txt", b"A")
        self.assertEqual(self.deposit(), 0)
        self.assertEqual(self.fk.puts(), [])

    def test_504_then_success(self):
        self.mk({"a.txt": b"A", "b.txt": b"B"})
        self.fk.fail["a.txt"] = [504]
        self.assertEqual(self.deposit(), 0)
        self.assertEqual(self.sleeps, [5])
        self.assertEqual(self.action("a.txt")["attempts"], 2)
        self.assertEqual(self.fk.tree()["v/x/a.txt"], b"A")

    def test_504_but_file_was_stored(self):
        self.mk({"a.txt": b"A"})
        self.fk.store_then_fail.add("a.txt")
        self.assertEqual(self.deposit(), 0)
        self.assertEqual(len(self.fk.puts()), 3)   # 2 folder creates + 1 file PUT; no second file PUT
        self.assertIn("confirmed by sha256", self.action("a.txt")["note"])

    def test_persistent_failure(self):
        self.mk({"a.txt": b"A", "b.txt": b"B"})
        self.fk.always_fail["a.txt"] = 504
        self.assertEqual(self.deposit(), 1)
        self.assertEqual(self.sleeps, [5, 15, 45, 5, 15])   # upload backoffs, then 2 verify re-list rounds
        a = self.action("a.txt")
        self.assertEqual(a["action_taken"], "failed")
        self.assertEqual(a["attempts"], 4)
        self.assertIn("504", a["error"])
        self.assertEqual(self.action("b.txt")["action_taken"], "uploaded-new")
        self.assertEqual(self.receipt["verification"]["failed_uploads"], ["a.txt"])
        self.assertEqual(self.receipt["verification"]["missing"], 1)
        self.assertEqual(self.receipt["status"], "failed")

    def test_permanent_4xx_not_retried(self):
        self.mk({"a.txt": b"A"})
        self.fk.always_fail["a.txt"] = 403
        self.assertEqual(self.deposit(), 1)
        self.assertEqual(self.sleeps, [5, 15])   # only the verification re-list rounds
        self.assertEqual(self.action("a.txt")["attempts"], 1)

    def test_aborts_after_three_consecutive_failed_files(self):
        self.mk({"f%d.txt" % i: b"x%d" % i for i in range(5)})
        for i in range(5):
            self.fk.always_fail["f%d.txt" % i] = 403
        self.assertEqual(self.deposit(), 1)
        self.assertEqual([self.action("f%d.txt" % i)["action_taken"] for i in range(5)],
                         ["failed"] * 3 + ["not-attempted"] * 2)

    def test_differing_blocked_without_flag(self):
        self.mk({"a.txt": b"NEW", "b.txt": b"B"})
        self.fk.seed("v/x/a.txt", b"OLD")
        self.assertEqual(self.deposit(), 3)
        self.assertEqual(self.fk.puts(), [])
        self.assertEqual(self.fk.tree()["v/x/a.txt"], b"OLD")
        self.assertEqual(self.action("a.txt")["action_taken"], "blocked-differs")
        self.assertEqual(self.action("b.txt")["action_taken"], "not-attempted")
        self.assertEqual(self.receipt["status"], "blocked-differing-files")

    def test_differing_with_flag_new_version(self):
        self.mk({"a.txt": b"NEW", "b.txt": b"B"})
        self.fk.seed("v/x/a.txt", b"OLD")
        n_nodes = len(self.fk.nodes)
        self.assertEqual(self.deposit("--allow-new-versions"), 0)
        self.assertEqual(self.fk.tree()["v/x/a.txt"], b"NEW")
        self.assertEqual(self.action("a.txt")["action_taken"], "uploaded-new-version")
        self.assertEqual(len(self.fk.nodes), n_nodes + 1)   # only b.txt added; a.txt updated in place

    def test_remote_only_files_reported_never_deleted(self):
        self.mk({"a.txt": b"A"})
        self.fk.seed("v/x/a.txt", b"A")
        self.fk.seed("v/x/old/z.txt", b"Z")
        self.assertEqual(self.deposit(), 0)
        self.assertEqual(self.receipt["other_remote"], ["old/z.txt"])
        self.assertEqual(self.receipt["verification"]["other"], 1)
        self.assertEqual(self.fk.tree()["v/x/old/z.txt"], b"Z")

    def test_hash_mismatch_after_upload_fails(self):
        self.mk({"a.txt": b"A"})
        self.fk.corrupt.add("a.txt")
        self.assertEqual(self.deposit(), 1)
        self.assertEqual(self.receipt["verification"]["mismatch"], 1)
        self.assertEqual(self.action("a.txt")["verified"], "mismatch")

    def test_dry_run_writes_nothing_remote(self):
        self.mk({"a.txt": b"A", "b.txt": b"B"})
        self.fk.seed("v/x/a.txt", b"A")
        self.assertEqual(self.deposit("--dry-run"), 0)
        self.assertEqual(self.fk.puts(), [])
        self.assertEqual(self.receipt["status"], "dry-run")
        self.assertEqual(self.action("b.txt")["action_taken"], "planned-upload")

    def test_dry_run_default_writes_no_receipt(self):
        self.mk({"a.txt": b"A"})
        rc = od.run([str(self.local), "v/x", "--dry-run"], client=self.client, lock_path=self.lock,
                    ps_fn=lambda: "", out=self.lines.append)
        self.assertEqual(rc, 0)
        self.assertFalse((self.tmp / "stage.osf_receipt.json").exists())
        self.assertTrue((self.tmp / "stage.SHA256SUMS").exists())

    def test_default_receipt_next_to_staging_folder(self):
        self.mk({"a.txt": b"A"})
        rc = od.run([str(self.local), "v/x"], client=self.client, lock_path=self.lock,
                    ps_fn=lambda: "", out=self.lines.append)
        self.assertEqual(rc, 0)
        self.assertTrue((self.tmp / "stage.osf_receipt.json").exists())

    def test_dry_run_blocked_exit_3(self):
        self.mk({"a.txt": b"NEW"})
        self.fk.seed("v/x/a.txt", b"OLD")
        self.assertEqual(self.deposit("--dry-run"), 3)
        self.assertEqual(self.fk.puts(), [])

    def test_ds_store_ignored_and_bad_args(self):
        self.mk({"a.txt": b"A", ".DS_Store": b"junk"})
        self.assertEqual(self.deposit(), 0)
        self.assertEqual(len(self.receipt["files"]), 1)
        self.assertEqual(od.run([str(self.tmp / "nope"), "v"], client=self.client, lock_path=self.lock,
                                ps_fn=lambda: "", out=self.lines.append), 2)
        self.assertEqual(od.run([str(self.local), "../x"], client=self.client, lock_path=self.lock,
                                ps_fn=lambda: "", out=self.lines.append), 2)


class TestLock(Base):
    def spawn(self, argv):
        p = subprocess.Popen(argv)
        self.addCleanup(lambda: (p.kill(), p.wait()))
        return p

    def test_live_holder_refuses(self):
        self.mk({"a.txt": b"A"})
        p = self.spawn([sys.executable, "-c", "import time;time.sleep(60)", "osf_deposit.py"])
        self.lock.write_text(json.dumps({"pid": p.pid, "started_utc": "2026-11-12T00:00:00+00:00"}))
        self.assertEqual(self.deposit(), 4)
        self.assertEqual(self.fk.puts(), [])
        self.assertTrue(self.lock.exists())          # not removed by the refused run
        self.assertEqual(json.loads(self.lock.read_text())["pid"], p.pid)

    def test_stale_dead_pid_taken_over(self):
        self.mk({"a.txt": b"A"})
        p = subprocess.Popen([sys.executable, "-c", "pass"])
        p.wait()
        self.lock.write_text(json.dumps({"pid": p.pid, "started_utc": "x"}))
        self.assertEqual(self.deposit(), 0)
        self.assertFalse(self.lock.exists())

    def test_reused_pid_is_stale(self):
        self.mk({"a.txt": b"A"})
        p = self.spawn([sys.executable, "-c", "import time;time.sleep(60)"])
        self.lock.write_text(json.dumps({"pid": p.pid, "started_utc": "x"}))
        self.assertEqual(self.deposit(), 0)

    def test_corrupt_old_lock_is_stale_fresh_is_not(self):
        self.mk({"a.txt": b"A"})
        self.lock.write_text("garbage")
        self.assertEqual(self.deposit(), 4)          # fresh and unreadable: refuse
        old = time.time() - 3600
        os.utime(self.lock, (old, old))
        self.assertEqual(self.deposit(), 0)

    def test_lock_written_while_running(self):
        self.mk({"a.txt": b"A"})
        seen = {}
        orig = self.client.list_remote
        def spy(path):
            seen.update(json.loads(self.lock.read_text()))
            return orig(path)
        self.client.list_remote = spy
        self.assertEqual(self.deposit(), 0)
        self.assertEqual(seen["pid"], os.getpid())
        self.assertIn("started_utc", seen)

    def test_other_osf_upload_process_refuses(self):
        self.mk({"a.txt": b"A"})
        script = self.tmp / "osf_upload.py"
        script.write_text("import time\ntime.sleep(60)\n")
        p = self.spawn([sys.executable, str(script), "somedir", "v1"])
        time.sleep(0.5)
        self.assertEqual(self.deposit(ps=od.ps_text), 4)
        self.assertTrue(any("osf_upload" in l or "another" in l for l in self.lines))
        self.assertEqual(self.fk.puts(), [])

    def test_ps_parser(self):
        ps = ("100 /usr/bin/python3 /x/osf_upload.py a b\n"
              "101 zsh -ic python3 osf_deposit.py a b\n"
              "102 python3 -u /y/osf_deposit.py a b\n"
              "103 vim osf_deposit.py\n"
              "104 /opt/Python3 /y/other.py osf_deposit.py\n")
        self.assertEqual(od.other_runners(ps, 102), [100])
        self.assertEqual(od.other_runners(ps, 0), [100, 102])


if __name__ == "__main__":
    unittest.main()
