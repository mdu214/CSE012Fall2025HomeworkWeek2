# tests/test_q9.py
import importlib
import io
import sys
import pathlib

# Add parent directory (where q1.py lives) to sys.path
sys.path.append(str(pathlib.Path(__file__).resolve().parents[1]))

def test_q9_perimeter():
    mod = importlib.import_module("q9")
    assert hasattr(mod, "rectangle_perimeter")
    result = mod.rectangle_perimeter(10, 4)
    assert result == 28

