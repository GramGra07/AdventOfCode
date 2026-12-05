import utils
import math
lines = utils.getDay(5, False, "AoC_2026/Day_5/day5_1_demo.in").splitlines()
result = 0

def apply(command, i):
    command = command.strip('[').strip(']')
    if '*' in command:
        return i*int(command.strip('*'))
    elif '/' in command:
        return math.floor(i/int(command.strip('/')))
    elif '->' in command:
        first, second = command.split('->')
        return int(str(i).replace(first,second))
    elif 'oct' in command:
        return int(f"{i:o}")
    elif 'bksp' in command:
        if (len(str(i))>1):
            return int(str(i)[0:-1])
        else:
            return 0
    else:
        i = str(i)
        i += str(command)
        return int(i)
#brute force
line = lines[0]
commands = line.split(' ')
summable = set()
for i in range(len(commands)):
    for j in range(len(commands)):
        for k in range(len(commands)):
            su = apply(commands[k], apply(commands[j], apply(commands[i],0)))
            summable.add(su)
            # print(commands[i],commands[j], commands[k], '=' ,su)
# print(summable)
result = sum(summable)

print(result)
utils.assertion(result,5,1,2026)