# First recompute of v1.8's J

A single script, `recompute_v1_8_j.py`, that recomputes the J values behind the v1.8 note from the locked v1.8 results alone. It is separate from the other two sets and shares no code with them.

## What it does

It reads two locked files, the instrument table and the verdicts JSON, and computes J two ways: as the scorer implements it (mean overlap over the pairs of models that both name the brand) and as the pre-registration defines it (mean over all model pairs of the six-model panel with a non-empty union). It then computes the chance-corrected form, J_adj, using the exact hypergeometric expectation for random frame sets of the observed sizes, and the Spearman correlations with phi and with mean recall, once on floating-point values and once with exact fractions so that equal values share a rank.

## Inputs

Both files are read with `git show` from the tag `v1.8-results-r1` (85d2202): `osf/methodology/v1_8/v1_8_instrument_table.csv` and `osf/methodology/v1_8/v1_8_verdicts.json`. No working tree is touched.

## Run

```
python3 corrections/dec15_recompute/dec05_first_recompute/recompute_v1_8_j.py /path/to/repository
```

The one argument is the path of a checkout that has the tag (default: the current folder). It needs Python 3 with numpy and scipy, makes no network connection and calls no model.

## Output

The script prints its values to the screen. `recompute_v1_8_j.out.txt` holds that printed output; a rerun reproduces it byte for byte. The v1.8 note cites these values first, and `j_recompute/` rebuilds them with the full registered definitions.
