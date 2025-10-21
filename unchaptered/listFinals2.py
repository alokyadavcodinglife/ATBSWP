import random

testBatchSize = 1
testBatchSizeLimit = 500
batch = []
repetitionCount = 0

def checkPastNumbers(current):
    global repetitionCount
    if len(batch) >= 6:
        last_six = batch[-6:]
        if all(x == current for x in last_six):
            repetitionCount += 1

while testBatchSize < testBatchSizeLimit:
    newFlip = random.choice(["H", "T"])
    checkPastNumbers(newFlip)
    batch.append(newFlip)
    testBatchSize += 1

print("Batch:", batch)
print("Repetitions of 6 in a row:", repetitionCount)
print("Chance of Streak: %s%%" % (repetitionCount/100))
