def makeChunks(chunkSize, line):
    currChunk = []
    for i in range(len(line)):
        currChunk.append(line[i])
        if len(currChunk) == chunkSize:
            yield currChunk
            currChunk = []

line = "".join([line.replace("\n", "") for line in open("data.txt").readlines()])

def checkChunks(chunks, indexCheck, val):
    for i in range(len(chunks)):
        currVal = chunks[i][indexCheck]
        if val == '?' and currVal != '?':
            val = currVal
        elif currVal == '?':
            continue
        elif not (currVal != '?' and currVal == val):
            return False
    return True

def checkIndex(indexCheck, chunks):
    val = chunks[0][indexCheck]
    if (checkChunks(chunks, indexCheck, val)):
        return True
    else:
        return False

chunkSize = 1

while True:
    chunks = [c for c in makeChunks(chunkSize, line)]
    found = True
    for indexCheck in range(chunkSize):
        if not checkIndex(indexCheck, chunks):
            found = False
            break
    if (found == True):
        break
    chunkSize += 1

print(chunkSize)
