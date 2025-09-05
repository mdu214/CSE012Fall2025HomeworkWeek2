# tests/test_q1.py
import importlib
import io
import sys
import pathlib

# Add parent directory (where q1.py lives) to sys.path
sys.path.append(str(pathlib.Path(__file__).resolve().parents[1]))

def test_q1_output():
    mod = importlib.import_module("q1")
    captured = io.StringIO()
    sys.stdout = captured
    importlib.reload(mod)
    sys.stdout = sys.__stdout__
    output = captured.getvalue().strip()
    assert output == "RECTANGLE"

