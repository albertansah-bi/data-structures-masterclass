"""Makes tickets for the robot's cake party. The numbers are made up.

You do not need to read this file. The other programs use make_tickets.
"""
import random


def make_tickets(how_many):
    """Different numbers, but the last ticket is a copy of the one before it."""
    random.seed(10)      # the same "random" tickets every time
    tickets = random.sample(range(1_000_000, 10_000_000), how_many - 1)
    tickets.append(tickets[-1])
    return tickets
