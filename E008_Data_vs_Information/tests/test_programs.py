"""Runs every Episode 8 program and checks that it shows what the video says."""
import subprocess
import sys
from pathlib import Path

FOLDER = Path(__file__).resolve().parent.parent / "python"
sys.path.insert(0, str(FOLDER))
sys.dont_write_bytecode = True


def run(name):
    """Run one program. Give back what it shows, and any error lines."""
    done = subprocess.run([sys.executable, "-B", name], cwd=FOLDER,
                          capture_output=True, text=True, timeout=30)
    return done.stdout, done.stderr.splitlines()


def test_last_challenge():
    shown, errors = run("last_challenge.py")
    assert shown == ""
    assert errors[-1] == "ZeroDivisionError: division by zero"
    assert run("average_fixed.py") == ("5.0\nNone\n", [])


def test_good_names():
    assert run("good_names.py") == ("37\n37\n", [])


def test_eight_notes():
    assert run("eight_notes.py") == (
        "9 3\n10 18\n14 5\n16 3\nchocolate 13\nlemon 16\n", [])


def test_the_year_of_sales():
    from shop import sales
    assert len(sales) == 10000
    assert {sale.day for sale in sales} == set(range(1, 366))
    assert any(sale.name == "Mia" for sale in sales)


def test_pile_and_boxes_agree():
    assert run("pile.py") == ("80 cakes\n10000 looks\n", [])
    assert run("boxes.py") == ("80 cakes\n25 looks\n", [])


def test_challenge_with_the_pile():
    # How many looks do the boxes need? Tell us in the comments.
    assert run("challenge.py") == ("3650000 looks with the pile\n", [])


if __name__ == "__main__":
    for name, check in list(globals().items()):
        if name.startswith("test_"):
            check()
            print("OK", name)
