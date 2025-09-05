# tests/test_q10.py
import importlib
import io
import sys
from unittest.mock import patch
import pathlib

# Add parent directory (where q1.py lives) to sys.path
sys.path.append(str(pathlib.Path(__file__).resolve().parents[1]))

def test_q10_valid_shape():
    mod = importlib.import_module("q10")
    with patch("builtins.input", side_effect=["circle", "quit"]):
        captured = io.StringIO()
        sys.stdout = captured
        importlib.reload(mod)
        sys.stdout = sys.__stdout__
        output = captured.getvalue().lower()
        assert "valid shape" in output

def test_q10_invalid_shape():
    mod = importlib.import_module("q10")
    with patch("builtins.input", side_effect=["hexagon", "quit"]):
        captured = io.StringIO()
        sys.stdout = captured
        importlib.reload(mod)
        sys.stdout = sys.__stdout__
        output = captured.getvalue().lower()
        assert "unknown shape" in output

