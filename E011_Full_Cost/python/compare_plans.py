"""Measures the time and the extra memory of the plans. Your numbers will be different."""
import time
import tracemalloc

import find_fast
import find_slow
import find_sorted
from tickets import make_tickets


def seconds(plan, tickets):
    start = time.perf_counter()
    plan.find_double(tickets)
    return time.perf_counter() - start


def extra_bytes(plan, tickets):
    tracemalloc.start()
    plan.find_double(tickets)
    most = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    return most


def show(plan, how_many):
    # Each measurement gets its own copy, because sort changes the order.
    tickets = make_tickets(how_many)
    time_needed = seconds(plan, tickets.copy())
    room = extra_bytes(plan, tickets.copy())
    print(f"{plan.__name__:12} {how_many:>9,} tickets {time_needed:8.4f} s {room:>12,} bytes")


if __name__ == "__main__":
    show(find_slow, 2_000)
    for how_many in [2_000, 1_000_000]:
        show(find_sorted, how_many)
        show(find_fast, how_many)
