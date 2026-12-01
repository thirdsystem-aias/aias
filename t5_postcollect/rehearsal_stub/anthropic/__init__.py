"""SYNTHETIC REHEARSAL STUB -- NOT the Anthropic SDK. Put on PYTHONPATH only by rehearse_datalock_t5.sh, so that the
locked code_t5_v0_45.py --judge path runs end to end with no network call and nothing billed. Every judge request is
answered "R2" with zero usage (the locked tests' FakeInner pattern). Each request is appended to the file named by
T5_STUB_LOG (if set), so the rehearsal can count the requests the real run would send."""
import json
import os
from types import SimpleNamespace as NS

__version__ = "0.0.0-synthetic-stub"
STUB = True


class _Messages:
    def create(self, **kw):
        log = os.environ.get("T5_STUB_LOG")
        if log:
            with open(log, "a", encoding="utf-8") as f:
                f.write(json.dumps({"model": kw.get("model"), "max_tokens": kw.get("max_tokens"),
                                    "has_temperature": "temperature" in kw,
                                    "extra_body": kw.get("extra_body")}) + "\n")
        return NS(content=[NS(type="text", text="R2")], usage=NS(input_tokens=0, output_tokens=0),
                  stop_reason="end_turn")


class Anthropic:
    def __init__(self, *a, **k):
        self.messages = _Messages()
