"""Shared test helpers. Set SOLUTIONS=1 to run the tests against solutions/."""
import contextlib
import importlib.util
import io
import os
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(name):
    folder = "solutions" if os.environ.get("SOLUTIONS") else "questions"
    spec = importlib.util.spec_from_file_location(f"{folder}_{name}", ROOT / folder / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _clean(text):
    return "\n".join(line.rstrip() for line in text.rstrip().split("\n"))


def verify(func, args, expected, ordered=False, output=False):
    if output:
        screen = io.StringIO()
        with contextlib.redirect_stdout(screen):
            func(*deepcopy(args))
        assert _clean(screen.getvalue()) == _clean(expected)
        return
    got = func(*deepcopy(args))
    if isinstance(expected, float) and isinstance(got, (int, float)):
        assert abs(got - expected) < 1e-6
    elif isinstance(expected, bool) or expected is None:
        assert got is expected
    else:
        assert got == expected
        if ordered:
            assert list(got) == list(expected)
