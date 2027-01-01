"""Runs the Episode 11 programs and checks that they do what the video says."""
import subprocess
import sys
from pathlib import Path

FOLDER = Path(__file__).resolve().parent.parent / "python"
sys.path.insert(0, str(FOLDER))
sys.dont_write_bytecode = True

import compare_plans
import find_fast
import find_slow
import find_sorted
from tickets import make_tickets


def run(name):
    """Run one program. Give back what it shows, and any error lines."""
    done = subprocess.run([sys.executable, "-B", name], cwd=FOLDER,
                          capture_output=True, text=True, timeout=50)
    return done.stdout.splitlines(), done.stderr.splitlines()


def test_last_challenge():
    assert run("count_candles.py") == (
        ["3 guests: 9 candles", "6 guests: 18 candles", "12 guests: 36 candles"], [])


def test_one_more_place_moves_very_many_names():
    assert run("one_more.py") == (["499500 names moved"], [])


def test_doubling_moves_few_names():
    assert run("double.py") == (["1023 names moved"], [])


def test_exercise():
    assert run("hundred_guests.py") == (["128 places, 127 names moved"], [])


def test_challenge_runs():
    shown, errors = run("hundred_more.py")
    assert errors == [] and shown[0].startswith("1000 names in the book")


def test_python_list_grows_only_sometimes():
    # The exact steps belong to our Python versions. Others may grow a little differently.
    shown, errors = run("watch_a_list.py")
    assert errors == [] and 1 <= len(shown) < 20


def test_all_plans_find_the_same_ticket():
    for n in [2, 3, 10, 500]:
        tickets = make_tickets(n)
        double = tickets[-1]
        for plan in [find_slow, find_sorted, find_fast]:
            assert plan.find_double(tickets.copy()) == double


def test_no_double_gives_none():
    for plan in [find_slow, find_sorted, find_fast]:
        assert plan.find_double([]) is None
        assert plan.find_double([4071, 2958, 6613]) is None


def test_the_set_needs_the_most_memory():
    tickets = make_tickets(20_000)
    room = [compare_plans.extra_bytes(plan, tickets.copy()) for plan in [find_sorted, find_fast]]
    assert room[0] < room[1]
    small = make_tickets(1_000)
    assert compare_plans.extra_bytes(find_slow, small) < 2_000


if __name__ == "__main__":
    for name, check in list(globals().items()):
        if name.startswith("test_"):
            check()
            print("OK", name)
