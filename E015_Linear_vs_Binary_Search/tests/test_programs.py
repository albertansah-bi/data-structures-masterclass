"""Runs the Episode 15 programs and checks that they do what the video says."""
import random
import re
import subprocess
import sys
from bisect import bisect_left
from pathlib import Path

FOLDER = Path(__file__).resolve().parent.parent / "python"
sys.path.insert(0, str(FOLDER))
from contacts import by_halving, make_contacts  # noqa: E402
from look_one_by_one import one_by_one  # noqa: E402
from search import binary_search  # noqa: E402

SHELF = "Ada Ben Eva Ida Jon Kim Leo Mia Noa Pia Roy Sam Tom Uma Viv".split()


def run(name):
    result = subprocess.run([sys.executable, str(FOLDER / name)], capture_output=True, text=True, timeout=60)
    assert result.stderr == ""
    return result.stdout.splitlines()


class Watched(list):
    """A list that remembers which places somebody looked at."""

    def __init__(self, names):
        super().__init__(names)
        self.seen = []

    def __getitem__(self, place):
        if place not in self.seen:
            self.seen.append(place)
        return super().__getitem__(place)


def boxes_opened(names, target):
    row = Watched(names)
    binary_search(row, target)
    return [names[place] for place in row.seen]


def test_one_by_one():
    assert run("look_one_by_one.py") == ["(0, 1)", "(14, 15)", "(None, 15)"]


def test_one_by_one_works_in_any_order():
    mixed = SHELF[:]
    random.Random(1).shuffle(mixed)
    for name in SHELF:
        assert mixed[one_by_one(mixed, name)[0]] == name


def test_find_viv():
    assert run("find_viv.py") == ["Viv: 14", "Zoe: None"]


def test_the_boxes_in_the_story():
    assert boxes_opened(SHELF, "Viv") == ["Mia", "Sam", "Uma", "Viv"]
    assert boxes_opened(SHELF, "Zoe") == ["Mia", "Sam", "Uma", "Viv"]
    assert boxes_opened(SHELF, "Ben") == ["Mia", "Ida", "Ben"]
    assert boxes_opened(SHELF, "Jon") == ["Mia", "Ida", "Kim", "Jon"]
    wrong = [name for name in SHELF if name != "Ben"] + ["Ben"]
    assert boxes_opened(wrong, "Ben") == ["Noa", "Jon", "Eva", "Ada"]


def test_poor_ben():
    assert run("poor_ben.py") == ["Ben: None", "Ben: 1"]


def test_same_answers_as_python():
    for size in range(200):
        row = list(range(0, 2 * size, 2))
        for target in range(-1, 2 * size + 1):
            place = bisect_left(row, target)
            right = place if place < size and row[place] == target else None
            assert binary_search(row, target) == right


def test_small_letters():
    assert run("small_letters.py") == ["True", "True", "False"]


def test_without_plus_one_never_ends():
    program = subprocess.Popen([sys.executable, "-u", str(FOLDER / "without_plus_one.py")],
                               stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
    lines = [program.stdout.readline().strip() for _ in range(2000)]
    program.kill()
    program.wait()
    program.stdout.close()
    assert lines[:4] == ["low 0 high 14 middle 7", "low 7 high 14 middle 10",
                         "low 10 high 14 middle 12", "low 12 high 14 middle 13"]
    assert set(lines[4:]) == {"low 13 high 14 middle 13"}


def test_how_many_looks():
    lines = run("how_many_looks.py")
    assert lines[:3] == ["1 looks: 1 names", "2 looks: 3 names", "3 looks: 7 names"]
    assert lines[8] == "9 looks: 511 names"
    assert lines[9] == "10 looks: 1023 names"
    assert lines[-1] == "20 looks: 1048575 names"


def test_worst_day():
    papers = range(1000)
    assert max(by_halving(papers, paper) for paper in papers) == 10
    million = range(1_000_000)
    assert max(by_halving(million, number) for number in million) == 20


def test_twenty_times_bigger():
    places, times = 1, 0
    while places < 1_000_000:
        places, times = places * 2, times + 1
        if times == 10:
            assert places == 1024
    assert (times, places) == (20, 1_048_576)


def test_first_episode():
    assert run("first_episode.py") == ["One by one: 187964", "By halving: 20"]
    names = make_contacts()
    assert names[binary_search(names, "Grace Hughes-Khan")] == "Grace Hughes-Khan"


def test_once_or_often():
    walk, sorting, searches = [float(re.fullmatch(r"[a-z ]+: ([\d.]+) seconds", line)[1]) for line in run("once_or_often.py")]
    assert walk < sorting
    assert searches < sorting
    assert sorting + searches < 1000 * walk


def test_ready_made():
    assert run("ready_made.py") == ["Eva belongs in place 2", "['Ada', 'Ben', 'Eva', 'Kim', 'Leo']"]


def test_your_turn():
    assert run("your_turn.py") == ["place 7 Mia", "place 3 Ida", "place 5 Kim", "place 4 Jon"]


def test_find_the_bad_change():
    for first_bad in range(1, 1001):       # change 0 is good, change 1000 is bad
        good, bad, tests = 0, 1000, 0
        while bad - good > 1:
            middle = (good + bad) // 2
            tests += 1
            if middle >= first_bad:
                bad = middle
            else:
                good = middle
        assert bad == first_bad
        assert tests <= 10
