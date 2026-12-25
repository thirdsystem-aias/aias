"""config_v1_47.py -- every fixed number of the study in one place."""
import pathlib

STUDY = pathlib.Path(__file__).resolve().parents[1]
ROOT = STUDY.parents[2]
PREREG, DATA, ANCHOR = STUDY / "prereg", STUDY / "data", STUDY / "anchor"
PREREG_TAG = "v1.47-prereg-r1"
SOURCE, SOURCE_DIR = "origin/v0.80", "osf/v80/data"          # the answers; read only after v0.80 has its own result
MODELS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]
OURS, OTHERS = ("grid", "claude"), ("openai", "google")      # fitted on ours, tested on the others'
TRAITS = ["low_price", "pay_more", "trusted_name", "any_state", "unlike_others", "sixty_plus"]
SHRINK = 1.0          # chosen on older answers (tune_v1_47.py): the plain sum of squares of the trait parts is held back by this
FLOOR = 0.10          # a brand is judged if at least a tenth of the answers to our own 24 questions name it
MIN_GROUP = 3         # a group of the others' questions counts from three questions on
MIN_OURS = 20         # of our 24 questions, at least so many must have an answer from all three models
MIN_CATEGORIES = 12
BAR = 0.10            # share of the average's miss that the model has to take away
COVER_BAR = 0.80      # the printed margin is meant for 90%
A, B, WIDE = 0.287, 0.078, 1.658   # the margin, from tune_v1_47.py: half width = WIDE x root of p(1 - p)(A + B / questions)
USABLE = 0.20         # a brand figure is offered only if a margin of this size would have held 90% of the brands
