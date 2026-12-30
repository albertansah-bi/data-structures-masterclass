"""Runs every Episode 3 program and checks that it shows what the video says."""
import subprocess
import sys
from pathlib import Path

FOLDER = Path(__file__).resolve().parent.parent / "python"


def run(name, *typed):
    """Run one program. 'typed' holds the answers a person would type."""
    answers = "".join(line + "\n" for line in typed)
    done = subprocess.run([sys.executable, name], cwd=FOLDER, input=answers,
                          capture_output=True, text=True)
    return done.stdout, done.stderr.splitlines()


def test_simple_programs():
    assert run("puzzle.py") == ("34\n", [])
    assert run("about_me.py") == ("Ada\n36\n", [])
    assert run("birthday.py") == ("37\n", [])
    assert run("check_type.py") == ("<class 'int'>\n<class 'str'>\n", [])
    assert run("mix_text.py") == ("Ada is 37.\n", [])
    assert run("cake_boxes.py") == ("3.5\n3\n5\n", [])
    assert run("text_tools.py") == ("3\nADA\nAda\n", [])
    assert run("quiz.py") == ("5\n", [])
    assert run("challenge.py") == ("hahaha\n", [])


def test_programs_that_ask_questions():
    assert run("ask_name.py", "Ada")[0].endswith("Hello, Ada!\n")
    assert run("greeting.py", "Ada", "36")[0].endswith("Hello, Ada!\nNext birthday: 37\n")
    assert run("hours.py", "7")[0].endswith("168\n")


def test_the_robot():
    assert run("robot_cakes_wrong.py", "2", "3")[0].endswith("23\n")
    assert run("robot_cakes.py", "2", "3")[0].endswith("5\n")


def test_clear_errors():
    assert run("broken_mixed_types.py")[1][-1] == 'TypeError: can only concatenate str (not "int") to str'
    assert run("robot_cakes.py", "two")[1][-1] == "ValueError: invalid literal for int() with base 10: 'two'"


if __name__ == "__main__":
    for name, check in list(globals().items()):
        if name.startswith("test_"):
            check()
            print("passed:", name)
