def findDistance(currPos, instruction):
    colourOrders = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5
    }
    instVal = colourOrders[instruction]
    currVal = colourOrders[currPos]
    currTotal = 0
    if (instVal <= currVal):
        currTotal += 6
    currTotal += instVal - currVal
    return currTotal

nextBestColour = {
    "r": "v",
    "o": "r",
    "y": "o",
    "g": "y",
    "b": "g",
    "v": "b"
}

currColour = "r"
newInstructions = ""
total = 0

instructions = open("data.txt").readline().replace("\n", "")

while len(instructions) > 1:
    bestInstruction = currColour
    while instructions.find(bestInstruction) == -1:
        bestInstruction = nextBestColour[bestInstruction]
    newInstructions += bestInstruction
    total += findDistance(currColour, bestInstruction)
    currColour = bestInstruction
    instructions = instructions.replace(bestInstruction, "", 1)

newInstructions += instructions[0]
total += findDistance(currColour, instructions[0])

print(total)
