import utils

t = 0

start = 50
current = start
def do_work(input, current):
    print(f'was {current},{input}')
    dir = input[0].upper()
    change = int(input[1:])
    if dir == 'L':
        current = (current - change) % 100
    elif dir == 'R':
        current = (current + change) % 100
    print(f'current {current}')
    if current < 0 or current > 99:
        print("error")
    if current == 0:
        return current, 1
    return current, 0

f = utils.getDay(1).splitlines()
for line in f:
    current, found = do_work(line, current)
    t += found
print(t)