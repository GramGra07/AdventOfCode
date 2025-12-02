def is_invalid(id):
    # should find if the current digit is a palindrome (true)
    if (len(str(id))%2!=0):
        return False
    left = str(id)[0:len(str(id))//2]
    print(left)
    right = str(id)[len(str(id))//2:]
    print(right)
    return left == right

print(is_invalid(101))

with open("day2_1.in") as f:
    lines = f.readlines()[0]
    total = 0
    for r in lines.split(','):
        lower = int(r.split('-')[0].strip())
        upper = int(r.split('-')[1].strip())
        for i in range(lower,upper+1):
            if (is_invalid(i)):
                total += i

    print(total)
# FIRST TRY!