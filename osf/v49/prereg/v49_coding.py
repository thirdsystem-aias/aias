"""v0.49 coding (section 3.1, 5.4): v0.40's coder, imported unchanged from the pinned vendored copy, plus the
category-scoped bare-alias rule of r1 (R13 B2).

No network. The vendored files are byte-identical to `git show v0.40-acquisition-locked:<path>` and are checked
against their SHA-256 when this module is imported (parity gate D-P0 for the coder).

Primary rule ("r1"): a bare alias on v0.40's ambiguous list counts as a mention of its unit when the answer is to a
probe of that unit's own category; otherwise it stays excluded. Sensitivity S4 ("v40"): every bare ambiguous alias
excluded, as v0.40 did.
"""
import hashlib
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
VENDOR_V40 = HERE / "length_check" / "vendor" / "v40"
sys.dont_write_bytecode = True

CODER_PINS = {
    "scripts/score_v0_40.py": "9fd69115ea5260ee960894c578ce7c2fac293e0e8100955a3ca279b8583365e3",
    "scripts/stoprule_v0_40.py": "61c00dc2dde3acf357ad93e903eb3f507c1dce07420fe41254378c6cafbedcfc",
    "registries/out/airlines_current.csv": "cac2b51d90b61777ba13f1bd38a98e6e4604c2408825f904202c6b7581f05281",
    "registries/out/banks_current.csv": "d0ff94d024776458cee37ae09a6d89b583e0cdcec659b8854b78e59301752fa2",
    "registries/out/exits_and_controls.csv": "c3dda29772b2663d5c85f7005fb2733d4d74c4ccedb098d4d1310da96974c353",
    "registries/out/exit_cutoff_gaps.csv": "b9ecda6ca6c4fadcf87c82c16cf5503c2f4c516822f3c5e94443fc9d21164ea1",
    "prereg/probes_v0_40.json": "be66270135ee9101fe9fecef6552b1160a17dc1e0cfae42082e673744be9b306",
}


class CoderPinMismatch(Exception):
    pass


def verify_coder_pins(root=VENDOR_V40, pins=None):
    for rel, want in (CODER_PINS if pins is None else pins).items():
        p = Path(root) / rel
        if not p.is_file():
            raise CoderPinMismatch(f"pinned coder file missing: {rel}")
        got = hashlib.sha256(p.read_bytes()).hexdigest()
        if got != want:
            raise CoderPinMismatch(f"SHA-256 mismatch for {rel}: pinned {want[:12]}, found {got[:12]}")


verify_coder_pins()

_CACHE = {}


class Coder:
    """The frozen registry (35 current units) with v0.40's matchers."""

    def __init__(self):
        verify_coder_pins()
        os.environ.setdefault("AIAS_ROOT", str(HERE / "length_check" / "vendor"))
        scripts = str(VENDOR_V40 / "scripts")
        if scripts not in sys.path:
            sys.path.insert(0, scripts)
        import score_v0_40 as S
        self.S = S
        units, subjects, _gaps = S.load_registry(VENDOR_V40 / "registries")
        subjects = subjects + S.switch_controls(subjects, VENDOR_V40 / "prereg" / "probes_v0_40.json")
        self.units, self.subjects = units, subjects
        self.matchers = S.build_matchers(units, subjects)
        self.succ = {s["id"]: S.successor_names(s["successor"]) for s in subjects}
        self.unit_of = {u["id"]: u for u in units}
        # a retained brand's mentions count toward its share unit (D2, D12), as score_v0_40 does
        self.to_unit = {u["id"]: u["id"] for u in units}
        for s in subjects:
            if s["role"] == "control":
                for u in units:
                    if u["category"] == s["category"] and set(u["aliases"]) & set(s["aliases"]):
                        self.to_unit[s["id"]] = u["id"]
        self.unit_ids = [u["id"] for u in units]
        self.unit_category = {u["id"]: u["category"] for u in units}

    def mentions(self, text):
        return self.S.code_answer(text or "", self.matchers, self.succ)

    def units_named(self, text, probe_category, rule="r1"):
        """Distinct current units named in the answer, in order of first mention.
        rule 'r1': ambiguous bare aliases count when the unit's category equals the probe's category.
        rule 'v40': ambiguous bare aliases never count."""
        if rule not in ("r1", "v40"):
            raise ValueError("rule must be 'r1' or 'v40'")
        seen, order = set(), []
        for m in self.mentions(text):
            u = self.to_unit.get(m["entity"])
            if u is None or m["kind"] == "ghost":
                continue
            if m["ambiguous"]:
                if rule == "v40" or self.unit_category[u] != probe_category:
                    continue
            if u not in seen:
                seen.add(u)
                order.append(u)
        return order


def get_coder():
    if "c" not in _CACHE:
        _CACHE["c"] = Coder()
    return _CACHE["c"]
