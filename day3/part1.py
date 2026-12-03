class Grid:
    def __init__(self, lines):
        self.totalRows = len(lines)
        self.rows = []
        for line in lines:
            self.rows.append(list(line.replace("\n", "")))
        self.totalCols = len(self.rows[0])

    def getVal(self, x, y):
        return self.rows[y][x]

lines = open("data.txt").readlines()

grid = Grid(lines)

totalSquares = 0

for x in range(grid.totalRows):
    for y in range(grid.totalCols):
        size = min(grid.totalRows - x, grid.totalCols - y)
        for i in range(1, size):
            currSize = size - i
            outX = x + currSize
            outY = y + currSize

            topLeft = grid.getVal(x, y)
            topRight = grid.getVal(outX, y)
            bottomLeft = grid.getVal(x, outY)
            bottomRight = grid.getVal(outX, outY)

            if (topLeft == "#" and topRight == "#" and bottomLeft == "#" and bottomRight == "#"):
                totalSquares += 1

print(totalSquares)
