"""Runs the Episode 13 programs and checks that they do what the video says."""
import re
import subprocess
import sys
from pathlib import Path

FOLDER = Path(__file__).resolve().parent.parent / "python"
sys.path.insert(0, str(FOLDER))
from name_row import NameRow  # noqa: E402

SEVEN = ["Ada", "Ben", "Eva", "Kim", "Leo", "Mia", "Noa"]


def run(name):
    result = subprocess.run([sys.executable, str(FOLDER / name)], capture_output=True, text=True, timeout=60)
    assert result.stderr == ""
    return result.stdout.splitlines()


def fill(names, places=8):
    row = NameRow(places)
    for name in names:
        row.add(name)
    return row


def refuses(job, *values):
    try:
        job(*values)
    except IndexError:
        return True
    return False


def test_last_challenge():
    assert run("can_it_begin_here.py") == ["places to go past: 12.5", "index 12 begins at 1096", "index 13 begins at 1104"]


def test_the_wrong_way_loses_two_names():
    assert run("wrong_way.py") == ["['Ada', 'Ben', 'Eva', 'Kim', 'Tom', 'Leo', 'Leo', 'Leo']"]


def test_serve_tom():
    assert run("serve_tom.py") == ["['Ada', 'Ben', 'Eva', 'Kim', 'Tom', 'Leo', 'Mia', 'Noa']",
                                   "['Ada', 'Ben', 'Kim', 'Tom', 'Leo', 'Mia', 'Noa', None]",
                                   "Mia is at index 5", "Zoe is at index None"]


def test_same_result_as_a_python_list_at_every_place():
    for index in range(8):
        row, real = fill(SEVEN), list(SEVEN)
        row.insert(index, "Tom")
        real.insert(index, "Tom")
        assert row.boxes == real and row.count == 8
        row.delete(index)
        assert row.boxes == SEVEN + [None] and row.count == 7


def test_edges():
    full, empty = fill(SEVEN + ["Tom"]), NameRow(8)
    assert refuses(full.add, "Zoe") and refuses(full.insert, 0, "Zoe") and full.boxes == SEVEN + ["Tom"]
    assert refuses(empty.delete, 0) and empty.find("Mia") is None
    row = fill(SEVEN)
    for index in (-1, 8, 20):
        assert refuses(row.insert, index, "Zoe")
    for index in (-1, 7, 20):
        assert refuses(row.delete, index)
    assert row.boxes == SEVEN + [None]


def test_the_front_is_much_slower_than_the_back():
    back, front = [int(re.search(r"(\d+) millionths", line).group(1)) for line in run("front_or_back.py")]
    assert front > 100 * max(back, 1)


def test_always_at_the_front_is_much_slower():
    back, front = [float(re.search(r"([\d.]+) seconds", line).group(1)) for line in run("always_at_the_front.py")]
    assert front > 10 * back


def test_exercise():
    assert run("your_turn.py") == ["['Ada', 'Eva', 'Kim', 'Leo', None, None]", "['Zoe', 'Ada', 'Eva', 'Kim', 'Leo', None]"]
