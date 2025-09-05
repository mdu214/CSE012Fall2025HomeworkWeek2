# tests/test_q3.py
import importlib
import io
import sys

import pathlib

# Add parent directory (where q1.py lives) to sys.path
sys.path.append(str(pathlib.Path(__file__).resolve().parents[1]))

def test_q3_area():
    mod = importlib.import_module("q3")
    captured = io.StringIO()
    sys.stdout = captured
    importlib.reload(mod)
    sys.stdout = sys.__stdout__
    output = captured.getvalue().strip()
    assert output == str(3.14 * 7 * 7)

