"""Read-only: MQ_Lock of score_aias_4_0.py against the REAL repository (tag aias-4-0-prereg-r1, anchor, manifest).
Computes no statistic and writes nothing."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "osf/aias_4_0/scripts"))
import score_aias_4_0 as S  # noqa: E402

print(S.mq_lock(ROOT, S.CONFIG))
