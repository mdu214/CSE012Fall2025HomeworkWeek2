# tests/test_q6.py
import importlib
import io
import sys
import pathlib

# Add parent directory (where q1.py lives) to sys.path
sys.path.append(str(pathlib.Path(__file__).resolve().parents[1]))

def test_q6_largest_side():
    mod = importlib.import_module("q6")
    captured = io.StringIO()
    sys.stdout = captured
    importlib.reload(mod)
    sys.stdout = sys.__stdout__
    output = captured.getvalue().strip().lower()
    assert "b" in output or "12" in output

