"""Make ``app`` importable regardless of cwd.

The worker imports the backend application package (``app``). The backend lives in a sibling
directory (``api``); add it to sys.path so ``import app`` resolves whether
the worker is launched from the repo root or elsewhere. Run as:

    api/.venv/bin/python -m worker.main
"""
from __future__ import annotations

import sys
from pathlib import Path

_API_DIR = Path(__file__).resolve().parents[1] / "api"
if str(_API_DIR) not in sys.path:
    sys.path.insert(0, str(_API_DIR))
