data = open("./data.txt")

ids = {}

for line in data.readlines():
    line = line.strip().replace("\n", "")
    if (line in ids):
        ids[line] += 1
    else:
        ids[line] = 1

sortedIds = sorted(ids, key=ids.get, reverse=True)

multLimit = 3

total = 1

for i in range(multLimit):
    total *= int(sortedIds[i])

print(total)
