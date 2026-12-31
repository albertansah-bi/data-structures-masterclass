"""Runs the Episode 10 programs and checks that they do what the video says."""
import subprocess
import sys
from pathlib import Path

FOLDER = Path(__file__).resolve().parent.parent / "python"
sys.path.insert(0, str(FOLDER))
sys.dont_write_bytecode = True

import find_fast
import find_hidden
import find_slow
from tickets import make_tickets


def run(name):
    """Run one program. Give back what it shows, and any error lines."""
    done = subprocess.run([sys.executable, "-B", name], cwd=FOLDER,
                          capture_output=True, text=True, timeout=50)
    return done.stdout.splitlines(), done.stderr.splitlines()


def test_last_challenge():
    assert run("enough_lamps.py") == (["9 lamps make 512 patterns"], [])


def test_count_pairs():
    assert run("count_pairs.py") == (
        ["10 tickets: 45 looks", "20 tickets: 190 looks", "40 tickets: 780 looks"], [])


def test_count_halves():
    assert run("count_halves.py") == (["20 steps"], [])


def test_all_plans_find_the_same_ticket():
    for n in [2, 3, 10, 500]:
        tickets = make_tickets(n)
        double = tickets[-1]
        assert tickets.count(double) == 2
        for plan in [find_slow, find_hidden, find_fast]:
            assert plan.find_double(tickets) == double


def test_no_double_gives_none():
    for plan in [find_slow, find_hidden, find_fast]:
        assert plan.find_double([]) is None
        assert plan.find_double([4071, 2958, 6613]) is None


def test_race_order():
    # The times are different on every computer, but the order is not.
    shown, errors = run("race.py")
    assert errors == [] and len(shown) == 12
    slow, hidden, fast = [float(line.split()[2]) for line in shown[-3:]]
    assert slow > hidden > fast


def test_one_million():
    shown, errors = run("one_million.py")
    assert errors == [] and shown[0] == "Found: 3890574"


def test_three_candles_runs():
    shown, errors = run("three_candles.py")
    assert errors == [] and shown[0] == "Ada gets candle 1"


if __name__ == "__main__":
    for name, check in list(globals().items()):
        if name.startswith("test_"):
            check()
            print("OK", name)
