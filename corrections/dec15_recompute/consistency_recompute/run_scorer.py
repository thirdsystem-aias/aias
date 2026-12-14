"""Run a locked scorer script unchanged, after the common switches are applied."""
import sys, os, runpy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C
script = sys.argv[1]
sys.argv = [C.ROOT + "/" + script] + sys.argv[2:]
d = os.path.dirname(C.ROOT + "/" + script)
sys.path.insert(0, d)
runpy.run_path(C.ROOT + "/" + script, run_name="__main__")
