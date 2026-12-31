"""Runs every Episode 6 program and checks that it shows what the video says."""
import re
import subprocess
import sys
from pathlib import Path

FOLDER = Path(__file__).resolve().parent.parent / "python"


def run(name):
    """Run one program. Give back what it shows, and any error lines."""
    done = subprocess.run([sys.executable, name], cwd=FOLDER,
                          capture_output=True, text=True, timeout=30)
    return done.stdout, done.stderr.splitlines()


def test_last_challenge():
    assert run("last_challenge.py") == ("[1, 2, 3, 4]\n", [])
    assert run("real_copy.py") == ("[1, 2, 3]\n[1, 2, 3, 4]\n", [])


def test_two_lists_can_slip():
    assert run("two_lists_slip.py") == ("Mia gets 12 cakes.\n", [])


def test_making_objects():
    assert run("first_class.py") == ("Ada\n3\n", [])
    assert run("two_orders.py") == ("3\n10\n", [])


def test_printing_the_whole_object():
    shown, errors = run("print_whole_object.py")
    assert errors == []
    # The number at the end is different on every computer.
    assert re.fullmatch(r"<__main__\.Order object at 0x[0-9a-fA-F]+>\n", shown)


def test_methods():
    assert run("order_price.py") == ("6\n24\n", [])
    assert run("add_more.py") == ("5\n", [])


def test_one_list_of_orders():
    assert run("list_of_orders.py") == ("Ada gets 3 cakes.\nMia gets 5 cakes.\n", [])


def test_following_the_arrows():
    assert run("next_in_line.py") == ("Tom\nMia\nNone\n", [])
    assert run("one_by_one.py") == ("Ada\nTom\nMia\n", [])


def test_the_cake_queue():
    ada, tom, mia = ("Ada: 3 cakes, 6 coins\n", "Tom: 12 cakes, 24 coins\n",
                     "Mia: 5 cakes, 10 coins\n")
    assert run("cake_queue.py") == (ada + tom + mia + "Tom cancels.\n" + ada + mia, [])


def test_your_turn():
    assert run("quiz.py") == ("lemon\n", [])
    assert run("book.py") == ("False\nTrue\n", [])
    # What does it show? Run it and see. Here we only check that there is no error.
    assert run("challenge.py")[1] == []


def test_clear_errors():
    # Newer versions of Python word the hint in a slightly different way.
    message = run("broken_wrong_name.py")[1][-1]
    assert message.startswith("AttributeError: 'Order' object has no attribute 'cake'. Did you mean")
    assert "cakes" in message
    assert run("broken_no_self.py")[1][-1] == (
        "TypeError: Order.price() takes 0 positional arguments but 1 was given")


if __name__ == "__main__":
    for name, check in list(globals().items()):
        if name.startswith("test_"):
            check()
            print("passed:", name)
