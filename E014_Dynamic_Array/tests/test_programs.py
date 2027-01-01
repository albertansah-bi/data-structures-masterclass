"""Runs the Episode 14 programs and checks that they do what the video says."""
import random
import re
import subprocess
import sys
from pathlib import Path

FOLDER = Path(__file__).resolve().parent.parent / "python"
sys.path.insert(0, str(FOLDER))
from name_list import NameList  # noqa: E402


def run(name):
    result = subprocess.run([sys.executable, str(FOLDER / name)], capture_output=True, text=True, timeout=60)
    assert result.stderr == ""
    return result.stdout.splitlines()


def refuses(job, *values):
    try:
        job(*values)
    except IndexError:
        return True
    return False


def test_last_challenge():
    assert run("first_hundred.py") == ["one hundred deletes: 94950 moves", "all in one go: 900 moves"]
    names, moves = list(range(1000)), 0
    for _ in range(100):
        for place in range(len(names) - 1):
            names[place] = names[place + 1]
            moves += 1
        names.pop()
    assert moves == 94950 and names == list(range(100, 1000))


def test_zoe_gets_a_place():
    assert run("zoe_comes.py") == ["8 names, 8 places", "9 names, 16 places"]


def test_it_feels_like_a_list():
    assert run("like_a_list.py") == ["3", "Eva", "Hello Ada", "Hello Ben", "Hello Eva"]


def test_only_the_arrows_move():
    assert run("only_the_arrows.py") == ["still at the same address: True", "the text: 5000000 letters", "one arrow: 8 bytes"]


def test_half_is_a_trap_and_a_quarter_is_not():
    assert run("in_and_out.py") == ["smaller at a half: 16000 moves", "smaller at a quarter: 8 moves"]


def test_zoe_comes_and_goes_in_our_list():
    row = NameList()
    for number in range(8):
        row.add(number)
    for _ in range(1000):
        row.add("Zoe")
        assert row.pop() == "Zoe" and len(row.boxes) == 16


def test_same_as_a_python_list_after_every_step():
    random.seed(14)
    ours, real, longest = NameList(), [], 0
    for step in range(10_000):
        if random.random() < (0.6 if step < 4000 else 0.4):
            ours.add(step)
            real.append(step)
        elif real:
            assert ours.pop() == real.pop()
        else:
            assert refuses(ours.pop)
        longest = max(longest, len(real))
        assert len(ours) == len(real) and ours.boxes == real + [None] * (len(ours.boxes) - len(real))
        assert len(ours.boxes) >= 1
    assert longest > 500


def test_edges():
    empty = NameList()
    assert refuses(empty.pop) and len(empty) == 0
    for index in (-1, 0, 1):
        assert refuses(empty.__getitem__, index)
    empty.add("Ada")
    assert empty.pop() == "Ada"
    empty.add("Ben")
    assert empty[0] == "Ben" and refuses(empty.__getitem__, 1)


def test_moves_for_a_thousand_names():
    places = count = moves = slow_places = slow = 0
    places = slow_places = 1
    for count in range(1000):
        if count == places:
            places, moves = places * 2, moves + count
        if count == slow_places:
            slow_places, slow = slow_places + 1, slow + count
    assert (moves, slow) == (1023, 499500)


def test_pythons_own_list():
    lines = run("python_list.py")
    assert lines[0] == "17 names, 24 places" and "12 names, 24 places" in lines and "11 names, 16 places" in lines


def test_our_list_is_slower_but_not_by_much():
    ours, real = [float(re.search(r"([\d.]+) seconds", line).group(1)) for line in run("race.py")]
    assert real < ours < 30 * real


def test_exercise():
    assert run("your_turn.py") == ["9 names, 16 places", "4 names, 8 places"]
