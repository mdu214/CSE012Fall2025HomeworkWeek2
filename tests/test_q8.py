# tests/test_q8.py
import importlib
import io
import sys
import pathlib

# Add parent directory (where q1.py lives) to sys.path
sys.path.append(str(pathlib.Path(__file__).resolve().parents[1]))

def test_q8_triangle_count():
    mod = importlib.import_module("q8")
    captured = io.StringIO()
    sys.stdout = captured
    importlib.reload(mod)
    sys.stdout = sys.__stdout__
    output = captured.getvalue().strip().splitlines()
    expected = [f"This is triangle number {i}" for i in range(1, 6)]
    assert output == expected

