import utils
t = 0

start = 50
current = start
# now we need to count when we pass 0 and how many times
def do_work(input, current):
    print(f'was {current},{input}')
    dir = input[0].upper()
    change = int(input[1:])
    total = 0
    if dir == 'L':
        r = current % 100
        if r == 0:
            r = 100
        if change < r:
            count = 0
        else:
            count = 1+(change - r)//100
        current = (current - change) % 100
    elif dir == 'R':
        r = (100-current)%100
        if r == 0:
            r = 100
        if change < r:
            count = 0
        else:
            count = 1+(change - r)//100
        current = (current + change) % 100
    print(f'current {current}')
    if current < 0 or current > 99:
        print("error")
    if current == 0:
        return current,count
    return current, count

f = utils.getDay(1).splitlines()
for line in f:
    current, found = do_work(line, current)
    t += found
print(t)