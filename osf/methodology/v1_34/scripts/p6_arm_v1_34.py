#!/usr/bin/env python3
"""
p6_arm_v1_34.py -- AIAS(TM) v1.34: the P6 contingent arm. STUB. It refuses to run.

The arm cannot be coded until the t6 pre-registration locks (its file names, run counts and record identifier come from that
lock). The specification is in p6_arm_spec_v1_34.txt. No model is called and no file is read or written here.
"""
import sys

MESSAGE = ("REFUSED: the P6 contingent arm is not coded. It needs the locked t6 pre-registration; "
           "see p6_arm_spec_v1_34.txt. Stage 1 runs without the arm (and reports no P6 arm label) until its records exist.")


def main(argv=None):
    print(MESSAGE, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
