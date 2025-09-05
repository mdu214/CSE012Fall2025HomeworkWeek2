# tests/test_q4.py
import importlib
import io
import sys
import pathlib

# Add parent directory (where q1.py lives) to sys.path
sys.path.append(str(pathlib.Path(__file__).resolve().parents[1]))

def test_q4_types():
    mod = importlib.import_module("q4")
    captured = io.StringIO()
    sys.stdout = captured
    importlib.reload(mod)
    sys.stdout = sys.__stdout__
    output = captured.getvalue().strip().splitlines()
    assert any("int" in line for line in output)
    assert any("float" in line for line in output)

