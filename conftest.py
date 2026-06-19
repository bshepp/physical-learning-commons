# Ensures each code pillar is importable so tests can import the flat modules
# (commons/solver.py, harvest/harvest.py, ...) regardless of pytest's import mode.
import os
import sys

_ROOT = os.path.dirname(__file__)
for _pillar in ("commons", "harvest"):
    _path = os.path.join(_ROOT, _pillar)
    if _path not in sys.path:
        sys.path.insert(0, _path)
