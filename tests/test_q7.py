# tests/test_q7.py
import importlib
import io
import sys
import pathlib

# Add parent directory (where q1.py lives) to sys.path
sys.path.append(str(pathlib.Path(__file__).resolve().parents[1]))

def test_q7_shapes_upper():
    mod = importlib.import_module("q7")
    captured = io.StringIO()
    sys.stdout = captured
    importlib.reload(mod)
    sys.stdout = sys.__stdout__
    output = captured.getvalue().strip().splitlines()
    expected = ["CIRCLE", "SQUARE", "TRIANGLE", "RECTANGLE"]
    assert output == expected

