import utils


def findJ(bank):
    max = int(bank[0])
    maxI =0
    right = int(bank[-1])
    for i,b in enumerate(bank[:-1]):
        if int(b) > max:
            max = int(b)
            maxI = i
    for i,b in enumerate(bank[maxI+1:]):
        if int(b) > right:
            right = int(b)

    # print(max,right)
    return int(str(max)+str(right))


lines = utils.getDay(3).splitlines()
total = 0
for line in lines:
    line = line.strip('\n')
    if line:
        total+=findJ(line)
print(total)

# FIRST TRY