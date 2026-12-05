#!/usr/bin/env python3
"""Acquisition for AIAS v0.50 (#62), Design B: three pulls V1 to V3 of v0.43's 28 bundles with v0.43's terms and
request parameters, range fixed at 2025-05-04 to 2027-01-30, on Wed 2027-02-03, Thu 2027-02-04 and Fri 2027-02-05
(each at least 24 hours after the previous pull's last request), and one make-up request per missing bundle on
the next UTC day. Nothing here may run before the lock; the kit's tests run it in mock mode only.

  pull --n 1|2|3       one pull: 28 requests, each re-sent up to twice the same day (v0.43 s4.4)
  makeup --n 1|2|3     one make-up request per bundle recorded missing in pull n (next UTC day, same range)

Guards, every sub-command: tag v0.50-prereg-r1 on origin; osf/v50/anchor/osf_anchor_v0_50.json exists; UTC time
not before 2027-02-03 06:00; pull n-1 complete and its last request (make-ups included) at least 24 hours
earlier; no other acquire_* process running; SERPAPI_KEY set; the account's searches left at least 84, read from
SerpAPI's account endpoint before each pull (confirm at the lock that this read is not billed); at most 45 sends
in any 60 minutes. `--mock DIR` replaces the network with v0.43's mock layer; `--tag-check`, `--now` and the
mock account file are mock-only. A mock pull writes _SYNTHETIC.json into its folder.
"""
import argparse
import datetime as dt
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "../../v43/scripts")))
sys.path.insert(0, HERE)
import trends_common_v0_43 as tc  # noqa: E402
import acquire_trends_v0_43 as a43  # noqa: E402
import score_v0_50 as s50  # noqa: E402

TAG = "v0.50-prereg-r1"
NOT_BEFORE = dt.datetime(2027, 2, 3, 6, 0, tzinfo=dt.timezone.utc)
RANGE = s50.RANGE
MIN_LEFT = 84            # 28 requests x 3 sends: the most one pull can use
PACE = (45, 3600.0)      # at most 45 sends in any 3600 s (SerpAPI's free plan: 50 an hour)
ACCOUNT_API = "https://serpapi.com/account.json"
SUBSTRATES = s50.SUBSTRATES
_SENT = []


class Refused(Exception):
    pass


def pull_dir(root, n, makeup=False):
    return os.path.join(root, "osf/v50/data/trends_raw", f"v50_pull_{n}" + ("_makeup" if makeup else ""))


def load_bundles(root):
    return a43.read_json(os.path.join(root, "osf/v43/registries/bundles_v0_43.json"))["substrates"]


def tag_on_origin(args):
    if args.tag_check != "git":
        if not args.mock:
            raise Refused("--tag-check present|absent is only allowed together with --mock")
        return args.tag_check == "present"
    out = subprocess.run(["git", "ls-remote", "--tags", "origin", TAG], cwd=args.root, capture_output=True,
                         text=True, timeout=60)
    return out.returncode == 0 and f"refs/tags/{TAG}" in out.stdout


def other_acquire_running():
    out = subprocess.run(["ps", "-axo", "pid=,command="], capture_output=True, text=True)
    me = os.getpid()
    for line in out.stdout.splitlines():
        pid, _, cmd = line.strip().partition(" ")
        if pid.isdigit() and int(pid) != me and "acquire_" in cmd and "python" in cmd and "grep" not in cmd:
            return cmd.strip()
    return None


def searches_left(args):
    if args.mock:
        p = os.path.join(args.mock, "_account.json")
        return a43.read_json(p).get("total_searches_left") if os.path.exists(p) else None
    import requests
    r = requests.get(ACCOUNT_API, params={"api_key": os.environ["SERPAPI_KEY"]}, timeout=60)
    return r.json().get("total_searches_left")


def check_guards(args, now):
    if now < NOT_BEFORE:
        raise Refused(f"UTC time {now.isoformat()} is before {NOT_BEFORE.isoformat()}")
    if not tag_on_origin(args):
        raise Refused(f"git tag {TAG} is not on origin")
    if not os.path.exists(os.path.join(args.root, "osf/v50/anchor/osf_anchor_v0_50.json")):
        raise Refused("osf/v50/anchor/osf_anchor_v0_50.json does not exist")
    if not args.mock:
        if not os.environ.get("SERPAPI_KEY"):
            raise Refused("SERPAPI_KEY is not set")
        other = other_acquire_running()
        if other:
            raise Refused(f"another acquisition is running: {other}")


def pace(args):
    """At most PACE[0] sends in any PACE[1] seconds (mock: counted, never slept)."""
    t = time.time() if not args.mock else len(_SENT) * 0.0
    recent = [x for x in _SENT if t - x < PACE[1]]
    if len(recent) >= PACE[0] and not args.mock:
        time.sleep(PACE[1] - (t - recent[0]) + 1)
    _SENT.append(time.time() if not args.mock else t)


def fetch_bundle(args, folder, sub, j, units, terms):
    """v0.43's fetch_bundle with v0.50's folder and windows; never re-requests a stored response."""
    fn = os.path.join(folder, f"{sub}_b{j}.json")
    if os.path.exists(fn):
        raise Refused(f"{fn} exists: no stored response is ever requested again")
    params = {"engine": "google_trends", "data_type": "TIMESERIES", "geo": "US", "tz": "0",
              "date": f"{RANGE[0].isoformat()} {RANGE[1].isoformat()}", "q": ",".join(terms)}
    attempts, final = [], None
    for _ in range(a43.MAX_ATTEMPTS):
        pace(args)
        st, js, err = a43.send(params, args)
        a = {"utc": a43.now_utc(args).isoformat(), "http_status": st, "error": err, "response": js}
        ser = None
        if err is None and isinstance(js, dict):
            try:
                ser = tc.parse_timeseries(js)
            except ValueError as e:
                a["error"] = f"no timeline: {e}"
        if ser is not None:
            ok, reasons = tc.mc_weekly(ser, RANGE[0], RANGE[1], s50.windows_needed("primary"), n_terms=len(terms))
            a["mc_weekly_ok"], a["mc_weekly_reasons"] = ok, reasons
            final = ser if ok else None
        attempts.append(a)
        if final is not None:
            break
    rec = {"step": os.path.basename(folder), "substrate": sub, "bundle": j, "units": units, "terms": terms,
           "params": params, "status": "ok" if final is not None else "missing",
           "fetched_utc": attempts[-1]["utc"], "n_attempts": len(attempts), "attempts": attempts}
    os.makedirs(folder, exist_ok=True)
    tc.dump_json(rec, fn)
    return rec


def records(folder):
    if not os.path.isdir(folder):
        return []
    return [a43.read_json(os.path.join(folder, x)) for x in sorted(os.listdir(folder))
            if x.endswith(".json") and not x.startswith("_")]


def last_request(root, n):
    ts = [a["utc"] for rec in records(pull_dir(root, n)) + records(pull_dir(root, n, True)) for a in rec["attempts"]]
    return max(dt.datetime.fromisoformat(t) for t in ts) if ts else None


def cmd_pull(args, now):
    bundles = load_bundles(args.root)
    n = args.n
    if os.path.isdir(pull_dir(args.root, n)) and records(pull_dir(args.root, n)):
        raise Refused(f"pull {n} already exists")
    if n > 1:
        prev = records(pull_dir(args.root, n - 1))
        if len(prev) != sum(len(bundles[s]["main_bundles"]) for s in SUBSTRATES):
            raise Refused(f"pull {n - 1} is not complete")
        gap = now - last_request(args.root, n - 1)
        if gap < dt.timedelta(hours=24):
            raise Refused(f"pull {n - 1}'s last request was {gap} ago (< 24 h)")
    left = searches_left(args)
    if left is None or left < MIN_LEFT:
        raise Refused(f"SerpAPI searches left = {left} (< {MIN_LEFT}); a paid request needs Pablo's go")
    folder = pull_dir(args.root, n)
    os.makedirs(folder, exist_ok=True)
    if args.mock:
        tc.dump_json({"synthetic": True, "mock_dir": args.mock}, os.path.join(folder, "_SYNTHETIC.json"))
    nreq = nmiss = sends = 0
    for s in SUBSTRATES:
        for j, units in enumerate(bundles[s]["main_bundles"]):
            rec = fetch_bundle(args, folder, s, j, units, [bundles[s]["terms"][u] for u in units])
            nreq += 1
            nmiss += rec["status"] != "ok"
            sends += rec["n_attempts"]
    tc.dump_json({"pull": n, "started_utc": now.isoformat(), "searches_left_before": left, "requests": nreq,
                  "missing": nmiss, "sends": sends}, os.path.join(folder, f"_run_v50_pull_{n}.json"))
    print(f"v50_pull_{n}: {nreq} requests, {nmiss} missing, {sends} sends")


def cmd_makeup(args, now):
    bundles = load_bundles(args.root)
    n = args.n
    main = {(r["substrate"], r["bundle"]): r for r in records(pull_dir(args.root, n))}
    if not main:
        raise Refused(f"pull {n} does not exist")
    last_main = max(dt.datetime.fromisoformat(a["utc"]) for r in main.values() for a in r["attempts"])
    if now.date() <= last_main.date():
        raise Refused("a make-up request is sent on the next UTC day")
    if now.date() > last_main.date() + dt.timedelta(days=1):
        raise Refused("a make-up request is sent on the next UTC day only")
    missing = [(s, j) for (s, j), r in sorted(main.items()) if r["status"] != "ok"]
    if not missing:
        print("no missing bundle: nothing to make up")
        return
    left = searches_left(args)
    if left is None or left < 3 * len(missing):
        raise Refused(f"SerpAPI searches left = {left} (< {3 * len(missing)})")
    folder = pull_dir(args.root, n, makeup=True)
    os.makedirs(folder, exist_ok=True)
    if args.mock:
        tc.dump_json({"synthetic": True, "mock_dir": args.mock}, os.path.join(folder, "_SYNTHETIC.json"))
    for s, j in missing:
        units = bundles[s]["main_bundles"][j]
        rec = fetch_bundle(args, folder, s, j, units, [bundles[s]["terms"][u] for u in units])
        print(f"make-up {s} b{j}: {rec['status']}")


def main(argv=None):
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--root", default=s50.ROOT)
    common.add_argument("--mock", default=None)
    common.add_argument("--tag-check", choices=["git", "present", "absent"], default="git")
    common.add_argument("--now", default=None)
    common.add_argument("--sleep", type=float, default=0.0)
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("pull", "makeup"):
        p = sub.add_parser(name, parents=[common])
        p.add_argument("--n", type=int, choices=[1, 2, 3], required=True)
    args = ap.parse_args(argv)
    try:
        now = a43.now_utc(args)
        check_guards(args, now)
        {"pull": cmd_pull, "makeup": cmd_makeup}[args.cmd](args, now)
    except (Refused, a43.Refused) as e:
        print(f"REFUSED: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
