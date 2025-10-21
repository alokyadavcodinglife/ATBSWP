import random, time, sys, copy

WIDTH = 70
HEIGHT = 20
cellSymbol = ' 1 '
deadCellSymbol = '   '
nextCells = []
for x in range(WIDTH):
    column = [] 
    for y in range(HEIGHT):
        if random.randint(0,100) == 3:
            column.append(cellSymbol)
        else:
            column.append(deadCellSymbol)
    nextCells.append(column) 
while True:
    print('\n' * 5)
    currentCells = copy.deepcopy(nextCells)
    for y in range(HEIGHT):
        for x in range(WIDTH):
            print(currentCells[x][y], end ='')
        print()
    for x in range(WIDTH):
        for y in range(HEIGHT):
            leftCoord =  (x - 1) % WIDTH
            rightCoord = (x + 1) % WIDTH
            aboveCoord = (y - 1) % HEIGHT
            belowCoord = (y + 1) % HEIGHT
            
            numNeighbors = 0
            if currentCells[leftCoord][aboveCoord] == cellSymbol:
                numNeighbors += 1
            if currentCells[x][aboveCoord] == cellSymbol:
                numNeighbors += 1
            if currentCells[rightCoord][aboveCoord] == cellSymbol:
                numNeighbors += 1
            if currentCells[leftCoord][y] == cellSymbol:
                numNeighbors += 1
            if currentCells[rightCoord][y] == cellSymbol:
                numNeighbors += 1
            if currentCells[leftCoord][belowCoord] == cellSymbol:
                numNeighbors += 1
            if currentCells[x][belowCoord] == cellSymbol:
                numNeighbors += 1
            if currentCells[rightCoord][belowCoord] == cellSymbol:
                numNeighbors += 1
            
            if currentCells[x][y] == cellSymbol and (numNeighbors == 2 or numNeighbors == 3):
                nextCells[x][y] = cellSymbol
            elif currentCells[x][y] == deadCellSymbol and numNeighbors ==3:
                nextCells[x][y] = cellSymbol
            else:
                nextCells[x][y] = deadCellSymbol
            
    time.sleep(0.01)
