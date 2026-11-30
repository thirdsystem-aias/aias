"""Find synthetic seeds whose class is A, B or U (draws 20; scratch repos under OUT). Synthetic only."""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rehearse_scorer_aias4 as R  # noqa: E402

out = {}
for seed in range(int(sys.argv[1]), int(sys.argv[2])):
    with tempfile.TemporaryDirectory() as d:
        root, cfg = R.build("PASS", Path(d) / "r", seed)
        try:
            dis = R.S.run("dissociation", root, cfg, n_perm=20, n_boot=20)
            c = dis["class"]
            print(seed, c["class"], c["G2"], c["G3"], dis["U4"]["n"], dis["H4_G_Joint"]["n"], flush=True)
        except R.S.Halt as e:
            print(seed, "HALT", str(e)[:120], flush=True)
