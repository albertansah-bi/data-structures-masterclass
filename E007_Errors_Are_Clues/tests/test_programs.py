"""Runs every Episode 7 program and checks that it shows what the video says."""
import subprocess
import sys
from pathlib import Path

FOLDER = Path(__file__).resolve().parent.parent / "python"


def run(name):
    """Run one program. Give back what it shows, and any error lines."""
    done = subprocess.run([sys.executable, "-B", name], cwd=FOLDER,
                          capture_output=True, text=True, timeout=30)
    return done.stdout, done.stderr.splitlines()


def one_change(before, after):
    """Give back the lines that are different in two programs."""
    a = (FOLDER / before).read_text().splitlines()
    b = (FOLDER / after).read_text().splitlines()
    assert len(a) == len(b)
    return [(x, y) for x, y in zip(a, b) if x != y]


def test_last_challenge():
    assert run("last_challenge.py") == ("0\n", [])
    assert run("counter_fixed.py") == ("2\n", [])
    assert len(one_change("last_challenge.py", "counter_fixed.py")) == 1


def test_the_text_in_the_list():
    shown, errors = run("broken_text_in_list.py")
    assert shown == ""
    assert errors[0] == "Traceback (most recent call last):"
    places = [line for line in errors if line.startswith("  File")]
    assert places[0].endswith("line 8, in <module>")
    assert places[1].endswith("line 4, in add_up")
    assert errors[-1] == "TypeError: unsupported operand type(s) for +: 'int' and 'str'"
    assert run("look_at_the_list.py") == ("[3, 12, '5']\n", [])
    assert run("text_in_list_fixed.py") == ("20\n", [])


def test_the_missing_coins():
    assert run("coins_wrong.py") == ("10\n", [])
    assert run("coins_look.py") == ("3 6\n12 24\n5 10\n10\n", [])
    assert run("coins_one_change.py") == ("3 6\n12 30\n5 40\n40\n", [])
    assert run("coins_fixed.py") == ("40\n", [])
    assert one_change("coins_wrong.py", "coins_fixed.py") == [
        ("    total = price(cakes)", "    total = total + price(cakes)")]


def test_the_offer():
    assert run("offer_wrong.py") == ("All tests pass.\n", [])
    shown, errors = run("broken_offer_edge.py")
    assert shown == ""
    assert errors[1].endswith("line 8, in <module>")
    assert errors[-1] == "AssertionError"
    assert run("offer_fixed.py") == ("All tests pass.\n", [])


def test_day_total():
    assert run("day_total.py") == ("All tests pass.\n39\n", [])
    shown, errors = run("broken_day_total.py")
    assert shown == ""
    assert "assert price(10) == 19" in errors[2]


def test_quiz():
    assert run("quiz.py") == ("0\n", [])
    assert run("quiz_fixed.py") == ("2\n", [])


def test_module_test():
    assert run("module_test.py")[0].endswith("0 of 5 correct\n")
    assert run("module_test_answers.py")[0].endswith("5 of 5 correct\n")


def test_challenge_starts_well():
    # Can you find a list that stops it? Tell us in the comments.
    assert run("challenge.py") == ("All tests pass.\n", [])


if __name__ == "__main__":
    for name, check in list(globals().items()):
        if name.startswith("test_"):
            check()
            print("OK", name)
