def find_double(tickets):
    for first in range(len(tickets)):
        for second in range(first + 1, len(tickets)):
            if tickets[first] == tickets[second]:
                return tickets[first]
