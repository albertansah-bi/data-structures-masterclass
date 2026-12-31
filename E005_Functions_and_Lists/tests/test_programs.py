"""Runs every Episode 5 program and checks that it shows what the video says."""
import subprocess
import sys
from pathlib import Path

FOLDER = Path(__file__).resolve().parent.parent / "python"


def run(name, *typed):
    """Run one program. 'typed' holds the answers a person would type."""
    answers = "".join(line + "\n" for line in typed)
    done = subprocess.run([sys.executable, name], cwd=FOLDER, input=answers,
                          capture_output=True, text=True, timeout=30)
    return done.stdout, done.stderr.splitlines()


def ask(*names):
    return "".join(f"How many cakes, {name}? " for name in names)


def test_last_challenge():
    assert run("last_challenge.py") == ("-2\n", [])


def test_making_and_calling_a_function():
    hello = "Welcome to the kitchen!\nWhat would you like?\n"
    assert run("never_called.py") == ("", [])
    assert run("welcome.py") == (hello * 2, [])
    assert run("show_order.py") == ("Ada wants 3 cakes.\nTom wants 12 cakes.\n", [])


def test_return_and_print_are_different():
    assert run("price.py") == ("12\n", [])
    assert run("price_not_returned.py") == ("12\nNone\n", [])


def test_lists():
    assert run("first_list.py") == ("[3, 12, 5, 2]\n4\n", [])
    assert run("pick_one.py") == ("Ada\nSam\n", [])
    assert run("change_list.py") == ("[3, 12, 5, 4]\n[6, 12, 5, 4]\n", [])


def test_adding_up():
    assert run("total_orders.py") == ("27\n", [])
    assert run("add_up.py") == ("27\n5\n", [])


def test_the_street():
    shown, errors = run("street_orders.py", "3", "1000", "12", "5")
    assert errors == []
    assert shown == (ask("Ada", "Tom") + "Please choose from 1 to 12.\n" + ask("Tom", "Mia")
                     + "[3, 12, 5]\nCakes to bake: 20\n")


def test_your_turn():
    assert run("quiz.py") == ("20\n", [])
    assert run("biggest.py") == ("12\n", [])
    assert run("challenge.py") == ("[1, 2, 3, 4]\n", [])


def test_clear_errors():
    assert run("broken_missing_value.py")[1][-1] == (
        "TypeError: show_order() missing 1 required positional argument: 'cakes'")
    assert run("broken_off_the_end.py")[1][-1] == "IndexError: list index out of range"


if __name__ == "__main__":
    for name, check in list(globals().items()):
        if name.startswith("test_"):
            check()
            print("passed:", name)
