"""Run with: python test_contacts.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from contacts import make_contacts, jumble, one_by_one, by_halving


def worst_case(size):
    """Most checks halving can ever need for a list of this size."""
    checks = 0
    while size > 0:
        checks += 1
        size //= 2
    return checks


names = make_contacts()
assert len(names) == len(set(names)) == 1_000_000
assert names == sorted(names)
assert sorted(jumble(names)) == names

assert by_halving([], "A") is None and one_by_one([], "A") is None
assert by_halving(["A"], "A") == 1
assert by_halving(names, "Nobody Here") is None

# every possible target, for every small size, matches the formula
for size in range(1, 300):
    small = list(range(size))
    assert max(by_halving(small, t) for t in small) == worst_case(size)

assert max(by_halving(names, n) for n in names[::11]) == 20
assert one_by_one(names, names[-1]) == 1_000_000
assert [worst_case(n) for n in (1_000, 1_000_000, 2_000_000, 1_000_000_000)] == [10, 20, 21, 30]
print("All tests passed")
