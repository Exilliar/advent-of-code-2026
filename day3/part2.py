class Grid:
    def __init__(self, lines):
        self.totalRows = len(lines)
        self.rows = []
        for line in lines:
            self.rows.append(list(line.replace("\n", "")))
        self.totalCols = len(self.rows[0])

    def getVal(self, x, y):
        if (x >= 0 and x < self.totalCols and y >= 0 and y < self.totalRows):
            return self.rows[y][x]
        return "."

lines = open("data.txt").readlines()

grid = Grid(lines)

totalSquares = 0

for y in range(grid.totalRows):
    for x in range(grid.totalCols):
        if (grid.getVal(x, y) != "#"):
            continue
        sizeX = grid.totalCols - x
        sizeY = grid.totalRows - y
        topLeft = grid.getVal(x, y)
        for testY in range(1, sizeX):
            currX = x + testY
            for testX in range(sizeY):
                if (testY == 0 and testX == 0):
                    continue
                currY = y + testX
                topRightX = x + testY
                topRightY = y + testX
                topRight = grid.getVal(topRightX, topRightY)

                bottomLeftX = x + (testX * -1)
                bottomLeftY = y + testY
                bottomLeft = grid.getVal(bottomLeftX, bottomLeftY)

                bottomRightX = topRightX + (testX * -1)
                bottomRightY = topRightY + testY
                bottomRight = grid.getVal(bottomRightX, bottomRightY)

                if (topLeft == "#" and topRight == "#" and bottomLeft == "#" and bottomRight == "#"):
                    totalSquares += 1

print(totalSquares)
