colors = ['r', 'o', 'y', 'g', 'b', 'v']

total = 0
patterns = []

def test(pattern: list, barcode: list):
    patternIndex = 0
    for bar in barcode:
        if bar != '?' and bar != pattern[patternIndex]:
            return False
        patternIndex += 1
        if (patternIndex == len(pattern)):
            patternIndex = 0
    return True

def patternMaker(size):
    if (size == 0):
        return []
    if (size == 1):
        return colors
    values = []
    for val in patternMaker(size - 1):
        for c in colors:
            values.append(c + val)
    return values

def possiblePatterns(pattern: list):
    questionLocations = [i for i in range(len(pattern)) if pattern[i] == '?']
    if (len(questionLocations) == 0):
        yield pattern
    for questionPattern in patternMaker(len(questionLocations)):
        testPattern = []
        currQuestionPatternIndex = 0
        for i in range(len(pattern)):
            if i in questionLocations:
                testPattern.append(questionPattern[currQuestionPatternIndex])
                currQuestionPatternIndex += 1
            else:
                testPattern.append(pattern[i])
        yield testPattern

def binaryMaker(size):
    if (size == 1):
        return ['0', '1']
    values = []
    for val in binaryMaker(size - 1):
        values.append('0' + val)
        values.append('1' + val)
    return values

# print(patternMaker(3))

for line in [list(line.replace("\n", "")) for line in open("data.txt").readlines()]:
    currentPattern = []
    for char in line:
        currentPattern.append(char)
        found = False
        for possiblePattern in possiblePatterns(currentPattern):
            if test(possiblePattern, line):
                total += len(possiblePattern)
                patterns.append((line, possiblePattern))
                found = True
                break
        if (found == True):
            break
        
print(total)
