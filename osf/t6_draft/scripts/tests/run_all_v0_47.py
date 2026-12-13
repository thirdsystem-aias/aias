"""Run every t6 (provisional v0.47) unit test (system Python with numpy). Usage: python3 osf/t6_draft/scripts/tests/run_all_v0_47.py
or, on lock day, python3 osf/v47/scripts/tests/run_all_v0_47.py: the tests are discovered in the folder this file sits in, and
the lock-files test reads the tree this file sits in (osf/t6_draft or osf/v47), so the lock-day run tests osf/v47.
(run as a script: v0.42's coder re-executes this file with a HOME shim when the worktree is not the main checkout).
No network: every provider call is stubbed."""
import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
os.chdir(ROOT)
for k in [k for k in os.environ if k.endswith("_API_KEY")]:      # no provider key reaches the tests
    del os.environ[k]
import socket                                                    # noqa: E402
_connect = socket.socket.connect


def _no_network(self, addr):
    if isinstance(addr, tuple) and addr and addr[0] not in ("127.0.0.1", "::1", "localhost"):
        raise OSError(f"network blocked in t6 tests: {addr}")
    return _connect(self, addr)


socket.socket.connect = _no_network
pattern = sys.argv[1] if len(sys.argv) > 1 else "test_*.py"
suite = unittest.defaultTestLoader.discover(os.path.dirname(os.path.abspath(__file__)), pattern=pattern)
result = unittest.TextTestRunner(verbosity=1).run(suite)
print("RESULT", "OK" if result.wasSuccessful() else "FAIL", result.testsRun,
      f"failures={len(result.failures)} errors={len(result.errors)} skipped={len(result.skipped)}")
sys.exit(0 if result.wasSuccessful() else 1)
