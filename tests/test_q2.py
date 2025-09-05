# tests/test_q2.py
import importlib
import io
import sys
import pathlib

# Add parent directory (where q1.py lives) to sys.path
sys.path.append(str(pathlib.Path(__file__).resolve().parents[1]))

def test_q2_output():
    mod = importlib.import_module("q2")
    captured = io.StringIO()
    sys.stdout = captured
    importlib.reload(mod)
    sys.stdout = sys.__stdout__
    output = captured.getvalue().strip()
    assert "length" in output and "width" in output
    assert "10" in output and "5" in output
