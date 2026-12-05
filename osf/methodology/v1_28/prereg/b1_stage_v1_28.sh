#!/bin/zsh
# Stage v1.19's locked scorer, Paper A's locked scorer and v1.19's pinned inputs into a scratch root (read only on
# the repo: git archive and git cat-file only). Blobs and SHA-256 values copied from v1.19's run log
# (osf/methodology/v1_19/outputs/run_log_v1_19.txt, section 2). Lane C3b, Thu 2026-12-03; r2 (lane C8, review R34
# N8): the scratch root is an argument, the script deletes nothing, and the repository is found from this script's
# own location.
#   zsh b1_stage_v1_28.sh <new or empty scratch folder>
#   python3 b1_tie_check_v1_28.py <that folder> <output json>
set -e
R="$1"
if [ -z "$R" ]; then echo "usage: $0 <new or empty scratch folder>"; exit 2; fi
if [ -e "$R" ] && [ -n "$(ls -A "$R" 2>/dev/null)" ]; then echo "REFUSED: $R exists and is not empty"; exit 2; fi
mkdir -p "$R"
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
git archive 23ba3cd osf/methodology/v1_19 osf/methodology/v1_12 osf/methodology/v1_7/data | tar -x -C "$R"
bad=0; n=0
while read c blob sha p; do
  [ -z "$c" ] && continue
  mkdir -p "$R/$(dirname $p)"
  git cat-file blob $blob > "$R/$p"
  got=$(shasum -a 256 "$R/$p" | cut -d' ' -f1)
  n=$((n+1))
  if [ "$got" = "$sha" ]; then echo "OK $c $blob $p"; else echo "BAD $c $blob $p $got"; bad=$((bad+1)); fi
done <<'EOF'
949be61 2868620df0937043b5b6d7e7a885817caea2141b 0c70bde10c7cbd79209f791e1447e8508d7bae66d911dae3bb12808ffa87c992 osf/methodology/v1_12/v112_verdicts.json
949be61 4855abd30f4a0eb1b980f558a16bd15d440ca1fc 06b7875042ee5f5c17676cab604a9d58ffd1a15102f1edc5d5f075bfd16e97b0 osf/methodology/v1_12/v112_unit_table.csv
949be61 47990d4d66cf267a91d4c81f5d72b77b01d916ad e23b66526b8e745a1d59098c2389daefbd07cc40e6bd271424a0eb7117106c11 osf/methodology/v1_12/data/v112_raw.jsonl
949be61 fc715a854c837934facb8094fc55cc8cbf49578f aefeef0aeeb4a564807502cd778a47bed5b66e592e80917f372d9af48f57041f osf/methodology/v1_12/data/coded/coding_record_v1_12.json
949be61 459c45374a175c98adb434b976d9fb3351119451 5cb33c898a57a8655ff8f858a0baa6ff981eba835fb7aed7bb6eeb2bce032843 osf/methodology/v1_12/data/coded/registry_v1_12.json
949be61 548c6485c5a24bb842fb25809be6dbf00155ed74 f40dfd27ff9a192d382b893e2bd67a7c8bef262bbfe90ea655c70a7bc211f006 osf/methodology/v1_12/data/coded/v112_mentions.csv
31c64c6 26de00942a0bc4f27c3506f1d5f7be895cd6a4aa f3109091f51af7899098d83a1d7b2080a26a06824caa5f6fc0486f3d6196d4bf osf/v42/data/t4_raw.jsonl
31c64c6 e9da93caaa5e2c4947dc268c6a0340e0279f014c 7aa246ee1b28a9bf4f55b8a5c124f099a75bb4ca029c0e42bf2ba1459c6323aa osf/v42/prereg/probes_v0_42.jsonl
31c64c6 e1d8005826d9236352523b140a5f7a8a84409cff f88da1797d6df48b423469d7da3eaac4531c31a5d89cd208ed279b47b17703b5 osf/v42/data/coded/v19_phase_a.csv
31c64c6 7fb571b51eac6e408eb4e48440b07bd9aa4b3ad7 347b740b23526dc6fc57e46e12468df5960a90bcd1fe3de55161d17670b247e0 osf/v42/data/coded/v19_phase_b.csv
31c64c6 5b44cef6f63cc590ad3074a4799cfdbba4846150 9193c5fe190ba236e33b64bd9bbb4a1a2cbbf00a905cb4486173a654eb274f5d osf/v42/data/coded/v20_phase_a.csv
31c64c6 5f765d9853c94bc0456531615a1bf384a3a65cdf 4e431c5a114d7e3fd45caa93ee17de0924ee999570d6ae89c45a1bb3f33ef0f1 osf/v42/data/coded/v20_phase_b.csv
31c64c6 99cf93cc7478b780170a8f27198e04753b8768b2 d0ec707ccbe8776281e7032ffb27a784b58bed8d2c1e146ec07c1b9d5f3b723d osf/v42/data/coded/v21_phase_a.csv
31c64c6 feb9d5f6297f98d6cff35b2f2237660b53dfc733 2f24958d8ebd1a248d1ee5a887247c34d7130f010f201f183e9eb240eedd3b26 osf/v42/data/coded/v21_phase_b.csv
31c64c6 f627bddc9342fadb188e0c9339b34dc62bd08928 70895b1e3a149446c59eafbac96f50e4e72ff301726317b15c4729cc14efd19a osf/v42/data/coded/v22_phase_a.csv
31c64c6 8dc39b9d39645658bf4786ff96258dd040a84126 eb0eb4ca4997fd8735055f185a4d4b4e10bf73edd3bc19c2893603c443899e68 osf/v42/data/coded/v22_phase_b.csv
31c64c6 696e53af0627a5e5e523c96267238908fb39f3a8 52a1c9d7a32ab1bd176eb39af68559a3336ec0442bd2ba52a5ef4a464802358e osf/v42/data/coded/v23_phase_a.csv
31c64c6 7f379235ecdc851f62acf14f15d0b63b68389bbb 1cb1b3c204e470be6dbb96d40bab7f90e6ec8be9b21aa2a1f39ba566c7a9f5a2 osf/v42/data/coded/v23_phase_b.csv
EOF
echo "STAGED $n files; bad=$bad"
shasum -a 256 "$R/osf/methodology/v1_19/scripts/score_v1_19.py" "$R/osf/methodology/v1_12/scripts/score_v1_12.py" "$R/osf/methodology/v1_19/outputs/v119_verdicts.json"
[ $bad -eq 0 ]
