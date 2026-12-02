
with open("input", "r") as file:
    inputData = file.read()

inputList = []
inputDict = {}
values = []
answer = 1

for line in inputData.splitlines():
    inputList.append(int(line))


for value in set(inputList):
    inputDict[value] = inputList.count(value)

for i in range(0,3):
    top = max(inputDict, key=inputDict.get)
    values.append(top)
    inputDict.pop(top)

for num in values:
    answer *= num

print(answer)
