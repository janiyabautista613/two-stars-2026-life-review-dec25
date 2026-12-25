"""Gate checks for the one-line entry: UTF-8, one line, 1-200 chars."""

import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def run_entry(out_dir):
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=str(out_dir))
    subprocess.run(
        [sys.executable, "-P", "-s", os.path.join(HERE, "main.py")],
        check=True,
        env=env,
    )
    with open(os.path.join(out_dir, "entry.txt"), "rb") as fh:
        return fh.read()


def test_entry_passes_the_gate(tmp_path):
    raw = run_entry(tmp_path)
    text = raw.decode("utf-8")  # raises unless valid UTF-8
    line = text.strip()
    assert line, "entry must not be blank"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry is {len(line)} characters"
    assert "2026" in line, "the review must be about 2026"


def test_entry_is_deterministic(tmp_path):
    first = run_entry(tmp_path / "a")
    second = run_entry(tmp_path / "b")
    assert first == second
