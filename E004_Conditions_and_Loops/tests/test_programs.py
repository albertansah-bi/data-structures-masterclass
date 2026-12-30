"""Runs every Episode 4 program and checks that it shows what the video says."""
import signal
import subprocess
import sys
import time
from pathlib import Path

FOLDER = Path(__file__).resolve().parent.parent / "python"
ASK = "How many cakes? "


def run(name, *typed):
    """Run one program. 'typed' holds the answers a person would type."""
    answers = "".join(line + "\n" for line in typed)
    done = subprocess.run([sys.executable, name], cwd=FOLDER, input=answers,
                          capture_output=True, text=True, timeout=30)
    return done.stdout, done.stderr.splitlines()


def cakes(first, last):
    return "".join(f"Baking cake {n}\n" for n in range(first, last + 1))


def test_simple_programs():
    assert run("last_challenge.py") == ("hahaha\n", [])
    assert run("compare.py") == ("True\nFalse\nTrue\n", [])
    assert run("running_total.py") == ("10\n", [])
    assert run("million_total.py") == ("500000500000\n", [])
    assert run("letters.py") == ("A\nd\na\n", [])
    assert run("fill_cup.py") == ("1\n2\n3\n4\n5\nFull!\n", [])
    assert run("quiz.py") == ("3\n", [])
    assert run("challenge.py") == ("-2\n", [])


def test_counting_cakes():
    assert run("copied_lines.py")[0] == cakes(1, 5)
    assert run("five_cakes.py")[0] == cakes(0, 4)
    assert run("one_to_five.py")[0] == cakes(1, 5)


def test_decisions():
    for order in ("0", "5", "12"):
        assert run("check_order.py", order)[0] == ASK + "Thank you.\n"
    for order in ("13", "1000"):
        assert run("check_order.py", order)[0] == ASK + "That is too many!\nThank you.\n"
    replies = {"-1": "No cakes today.", "0": "No cakes today.", "1": "Coming right up!",
               "12": "Coming right up!", "13": "That is too many!", "1000": "That is too many!"}
    for order, reply in replies.items():
        assert run("order_reply.py", order)[0] == ASK + reply + "\n"


def test_the_wrong_order_gives_the_wrong_reply():
    assert run("wrong_order.py", "0") == (ASK + "Coming right up!\n", [])


def test_the_robot():
    sorry = ASK + "Please choose from 1 to 12.\n"
    assert run("robot_orders.py", "1000", "0", "5")[0] == sorry * 2 + ASK + cakes(1, 5) + "Done!\n"
    assert run("robot_orders.py", "13", "12")[0] == sorry + ASK + cakes(1, 12) + "Done!\n"


def test_times_table():
    lines = run("times_table.py", "7")[0].splitlines()
    assert len(lines) == 10
    assert lines[0].endswith("1 x 7 = 7") and lines[-1] == "10 x 7 = 70"


def test_clear_errors():
    assert run("broken_one_equals.py")[1][-1] == (
        "SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?")
    assert run("broken_no_spaces.py")[1][-1] == (
        "IndentationError: expected an indented block after 'if' statement on line 2")


def test_the_loop_that_never_stops():
    """Let it run for one second, then press Ctrl and C, as the video shows."""
    program = subprocess.Popen([sys.executable, "-u", "broken_never_stops.py"], cwd=FOLDER,
                               stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
    time.sleep(1)
    assert program.poll() is None, "it should still be running"
    program.send_signal(signal.SIGINT)
    errors = program.communicate(timeout=10)[1]
    assert errors.splitlines()[-1].startswith("KeyboardInterrupt")


if __name__ == "__main__":
    for name, check in list(globals().items()):
        if name.startswith("test_"):
            check()
            print("passed:", name)
