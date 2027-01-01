names = ["Sam", "Ben", "Uma", "Ada", "Leo"]
for i in range(len(names)):
    if names[i] > names[i + 1]:
        names[i], names[i + 1] = names[i + 1], names[i]
