"""Runs every Episode 2 program and checks that it shows what the video says."""
import subprocess
import sys
from pathlib import Path

FOLDER = Path(__file__).resolve().parent.parent / "python"


def run(name):
    done = subprocess.run([sys.executable, name], cwd=FOLDER, capture_output=True, text=True)
    return done.stdout.splitlines(), done.stderr.splitlines()


def test_working_programs():
    assert run("first_program.py") == (["Hello!", "2 + 2", "4"], [])
    assert run("quiz.py") == (["10 + 5", "15", "The end"], [])
    assert run("minutes_in_a_week.py") == (["10080"], [])
    assert run("challenge.py") == (["34"], [])


def test_missing_quote_stops_everything():
    shown, error = run("broken_missing_quote.py")
    assert shown == []  # line 1 is fine, but it never runs
    assert "line 2" in error[0]
    assert error[-1] == "SyntaxError: unterminated string literal (detected at line 2)"


def test_capital_letter_gets_a_suggestion():
    shown, error = run("broken_capital_letter.py")
    assert shown == []
    assert error[-1] == "NameError: name 'Print' is not defined. Did you mean: 'print'?"


if __name__ == "__main__":
    for name, check in list(globals().items()):
        if name.startswith("test_"):
            check()
            print("passed:", name)
