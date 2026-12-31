"""Runs every Episode 9 program and checks that it shows what the video says."""
import subprocess
import sys
from pathlib import Path

FOLDER = Path(__file__).resolve().parent.parent / "python"


def run(name):
    """Run one program. Give back what it shows, and any error lines."""
    done = subprocess.run([sys.executable, "-B", name], cwd=FOLDER,
                          capture_output=True, text=True, timeout=30)
    return done.stdout.splitlines(), done.stderr.splitlines()


def test_last_challenge():
    assert run("report_with_boxes.py") == (["10000 looks with the boxes"], [])


def test_patterns_double():
    assert run("count_patterns.py") == (
        ["1 2", "2 4", "3 8", "4 16", "5 32", "6 64", "7 128", "8 256"], [])


def test_look_inside():
    assert 32 + 4 + 1 == 37
    assert run("look_inside.py") == (["00100101", "%"], [])


def test_too_big():
    shown, errors = run("too_big.py")
    assert shown == ["[37, 0, 0, 0]"]
    assert errors[-1] == "ValueError: byte must be in range(0, 256)"


def test_one_list_has_one_address():
    shown, errors = run("addresses.py")
    assert errors == []
    assert len(shown) == 2 and shown[0] == shown[1]


def test_how_much_room():
    # 28 bytes is what the usual 64-bit Python uses. Yours could be different.
    shown, errors = run("how_much_room.py")
    assert errors == []
    if sys.implementation.name == "cpython" and sys.maxsize > 2 ** 32:
        assert shown == ["28 bytes"]


def test_read_a_byte():
    assert run("read_a_byte.py") == (["65", "A"], [])


if __name__ == "__main__":
    for name, check in list(globals().items()):
        if name.startswith("test_"):
            check()
            print("OK", name)
