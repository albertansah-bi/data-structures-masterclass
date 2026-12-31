from time import perf_counter

import find_fast
import find_hidden
import find_slow
from tickets import make_tickets

for n in [1000, 2000, 4000, 8000]:
    tickets = make_tickets(n)
    for program in [find_slow, find_hidden, find_fast]:
        start = perf_counter()
        program.find_double(tickets)
        seconds = perf_counter() - start
        print(n, program.__name__, round(seconds, 4), "seconds")
