"""Runs the Episode 16 programs and checks that they do what the video says."""
import random
import re
import subprocess
import sys
from pathlib import Path

FOLDER = Path(__file__).resolve().parent.parent / "python"
sys.path.insert(0, str(FOLDER))
import bubble  # noqa: E402
import bubble_stop  # noqa: E402
import selection  # noqa: E402

SHELF = "Ada Ben Eva Ida Jon Kim Leo Mia Noa Pia Roy Sam Tom Uma Viv".split()
FIVE = "Sam Ben Uma Ada Leo".split()


def run(name, fails=False):
    result = subprocess.run([sys.executable, "-B", str(FOLDER / name)], capture_output=True, text=True, timeout=60)
    assert bool(result.stderr) == fails
    return result.stderr.splitlines() if fails else result.stdout.splitlines()


def walks_of_bubble_sort(names):
    """Return the shelf after each walk, and the number of swaps in each walk."""
    names, rows, swaps = names[:], [], []
    for last in range(len(names) - 1, 0, -1):
        count = 0
        for i in range(last):
            if names[i] > names[i + 1]:
                names[i], names[i + 1] = names[i + 1], names[i]
                count += 1
        rows.append(" ".join(names))
        swaps.append(count)
    return rows, swaps


def test_first_mia():
    assert run("first_mia.py") == ["first Mia: place 330", "looks: 10"]


def test_swap():
    assert run("swap.py") == ["Ben Ben", "Ben Sam"]


def test_five_boxes():
    assert run("five_boxes.py") == ["['Ada', 'Ben', 'Leo', 'Sam', 'Uma']"]
    assert run("selection.py") == ["['Ada', 'Ben', 'Leo', 'Sam', 'Uma']"]


def test_the_walks_in_the_story():
    rows, swaps = walks_of_bubble_sort(FIVE)
    assert rows == ["Ben Sam Ada Leo Uma", "Ben Ada Leo Sam Uma", "Ada Ben Leo Sam Uma", "Ada Ben Leo Sam Uma"]
    assert swaps == [3, 2, 1, 0]


def test_the_largest_is_home_after_one_walk():
    for seed in range(200):
        names = SHELF[:]
        random.Random(seed).shuffle(names)
        rows, _ = walks_of_bubble_sort(names)
        for walk, row in enumerate(rows, 1):
            assert row.split()[-walk:] == SHELF[-walk:]


def test_all_three_sort_like_python():
    for sort in (bubble.bubble_sort, bubble_stop.bubble_sort, selection.selection_sort):
        for seed in range(300):
            rng = random.Random(seed)
            row = [rng.randrange(20) for _ in range(rng.randrange(25))]
            right = sorted(row)
            assert sort(row) is None
            assert row == right


def test_too_far():
    assert run("too_far.py", fails=True)[-1] == "IndexError: list index out of range"


def test_two_evenings():
    assert run("two_evenings.py") == ["Already in order: 1", "Viv in front: 2", "Ada at the end: 14"]


def test_fourteen_swaps_on_both_evenings():
    _, monday = walks_of_bubble_sort(["Viv"] + SHELF[:14])
    _, tuesday = walks_of_bubble_sort(SHELF[1:] + ["Ada"])
    assert monday == [14] + [0] * 13
    assert tuesday == [1] * 14


def test_same_shelf():
    assert run("same_shelf.py") == ["bubble sort: 105 looks, 53 swaps", "selection sort: 105 looks, 11 swaps"]


def test_the_staircase():
    looks = {n: n * (n - 1) // 2 for n in (10, 15, 20, 40, 1000)}
    assert looks == {10: 45, 15: 105, 20: 190, 40: 780, 1000: 499_500}
    for n, number in looks.items():
        assert sum(range(1, n)) == number


def test_high_scores():
    assert run("high_scores.py") == ["[300, 210, 120, 90, 45]"]


def test_race():
    times = [float(t) for t in re.findall(r"([\d.e-]+) seconds", "\n".join(run("race.py")))]
    assert len(times) == 9
    bubble_time, selection_time, python_time = times[6:]
    assert python_time < selection_time < bubble_time
    assert bubble_time > 2.5 * times[3]


def test_your_turn():
    assert run("your_turn.py") == ["['Eva', 'Kim', 'Ben', 'Tom']", "['Eva', 'Ben', 'Kim', 'Tom']",
                                   "['Ben', 'Eva', 'Kim', 'Tom']"]
