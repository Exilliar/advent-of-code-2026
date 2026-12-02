colourOrders = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

currPos = "r"
total = 0

instructions = open("data.txt").readline().replace("\n", "")

for instruction in instructions:
    instVal = colourOrders[instruction]
    currVal = colourOrders[currPos]
    currTotal = 0
    if (instVal <= currVal):
        currTotal += 6
    currTotal += instVal - currVal
    total += currTotal
    currPos = instruction

print(total)
