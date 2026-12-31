"""Checks the module test. You do not need to change this file."""


def tin_works(Tin):
    first, second = Tin(), Tin()
    first.put(5)
    first.put(2)
    return first.coins == 7 and second.coins == 0


def run(greet, size, add_to, count_even, Tin):
    checks = [
        lambda: greet("Ada") == "Hello, Ada!" and greet("Tom") == "Hello, Tom!",
        lambda: [size(1), size(12), size(13)] == ["small", "small", "big"],
        lambda: [add_to(4), add_to(1), add_to(0)] == [10, 1, 0],
        lambda: [count_even([1, 2, 4]), count_even([]), count_even([7])] == [2, 0, 0],
        lambda: tin_works(Tin),
    ]
    right = 0
    for number, check in enumerate(checks, start=1):
        try:
            passed = check()
        except Exception:
            passed = False
        if passed:
            right = right + 1
        print(f"{number}. {'Correct' if passed else 'Not yet'}")
    print(f"{right} of 5 correct")
