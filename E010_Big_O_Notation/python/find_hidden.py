def find_double(tickets):
    seen = []
    for ticket in tickets:
        if ticket in seen:
            return ticket
        seen.append(ticket)
