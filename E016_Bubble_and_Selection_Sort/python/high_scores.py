def highest_first(points):
    for last in range(len(points) - 1, 0, -1):
        for i in range(last):
            if points[i] < points[i + 1]:
                points[i], points[i + 1] = points[i + 1], points[i]

scores = [120, 90, 300, 45, 210]
highest_first(scores)
print(scores)
