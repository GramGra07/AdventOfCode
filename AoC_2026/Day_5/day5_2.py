import utils
import math
from collections import deque
lines = utils.getDay(5, False, "AoC_2026/Day_5/day5_2_demo.in").splitlines()
result = 0
# idea here is to start at 0 (the first of the to visit), apply every possible key, 
# add the result of all possible keys to the list to visit and recurse
def exceeds(i):
    return len(str(i)) > 4
def apply(command, i):
    command = command.strip('[').strip(']')
    if '*' in command:
        s = i*int(command.strip('*'))
        return i if exceeds(s) else s
    elif '/' in command:
        s=math.floor(i/int(command.strip('/')))
        return i if exceeds(s) else s
    elif '->' in command:
        first, second = command.split('->')
        return int(str(i).replace(first,second))
    elif 'oct' in command:
        s = int(f"{i:o}")
        return i if exceeds(s) else s
    elif 'bksp' in command:
        if (len(str(i))>1):
            return int(str(i)[0:-1])
        else:
            return 0
    else:
        i = str(i)
        s = int(i+str(command))
        return int(i) if exceeds(s) else s
line = lines[0]
commands = line.split(' ')
summable = set()
visited = set()
toVisit = deque()
toVisit.append(0)
while len(toVisit)>0:
    root = toVisit.pop()
    for command in commands:
        value = apply(command,root)
        if not (value in visited):
            toVisit.append(value)
            visited.add(value)
        summable.add(value)
result = sum(summable)
print(result)
utils.assertion(result,5,2,2026)