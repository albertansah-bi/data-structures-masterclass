"""Runs the Episode 12 programs and checks that they do what the video says."""
import re
import subprocess
import sys
from pathlib import Path

FOLDER = Path(__file__).resolve().parent.parent / "python"


def run(name):
    result = subprocess.run([sys.executable, str(FOLDER / name)], capture_output=True, text=True, timeout=60)
    return result.stdout.splitlines(), result.stderr


def test_always_a_hundred_more_gets_slow():
    lines, _ = run("hundred_more.py")
    assert lines == ["1000 names: 4500 moved, 4.5 for each name", "10000 names: 495000 moved, 49.5 for each name"]


def test_the_sum_finds_the_same_number_as_python():
    lines, errors = run("find_address.py")
    start, size = map(int, re.findall(r"\d+", lines[0]))
    assert size == 8 and lines[1] == f"address: {start + 3 * 8}"
    assert lines[2:] == ["we find: 8", "Python says: 8"] and errors == ""


def test_every_jump_is_much_faster_than_walking():
    lines, _ = run("jump_or_walk.py")
    jumps = [int(line.split("-")[1].split()[0]) for line in lines[:3]]
    walk = float(re.search(r"([\d.]+) seconds", lines[3]).group(1))
    assert len(lines) == 4 and max(jumps) / 1_000_000_000 * 1000 < walk


def test_two_lists_have_the_same_size():
    lines, _ = run("names_in_a_list.py")
    short, long, list_1, list_2 = [int(re.search(r"(\d+) bytes", line).group(1)) for line in lines]
    assert short < long and list_1 == list_2


def test_too_far_stops_with_an_index_error():
    lines, errors = run("too_far.py")
    assert lines == ["berry"] and errors.strip().endswith("IndexError: list index out of range")


def test_exercise():
    lines, _ = run("where_is_it.py")
    assert lines == ["index 5 is at address 2020", "index 0 is at address 2000"]
