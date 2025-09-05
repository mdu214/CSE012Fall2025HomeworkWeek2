# tests/test_q5.py
import importlib
import io
import sys

import pathlib

# Add parent directory (where q1.py lives) to sys.path
sys.path.append(str(pathlib.Path(__file__).resolve().parents[1]))

def test_q5_square_or_rectangle():
    mod = importlib.import_module("q5")
    captured = io.StringIO()
    sys.stdout = captured
    importlib.reload(mod)
    sys.stdout = sys.__stdout__
    output = captured.getvalue().strip()
    assert output in ["This is a square!", "This is a rectangle."]

