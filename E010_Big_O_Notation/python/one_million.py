from time import perf_counter

from find_fast import find_double
from tickets import make_tickets

tickets = make_tickets(1000000)
start = perf_counter()
print("Found:", find_double(tickets))
print(round(perf_counter() - start, 2), "seconds")
