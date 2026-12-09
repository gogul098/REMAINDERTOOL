import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

# Tests use the committed example config, never your personal config.json, so they
# pass on a fresh clone and in CI. setdefault keeps an explicit TRACKER_CONFIG.
os.environ.setdefault("TRACKER_CONFIG", str(ROOT / "config.example.json"))
