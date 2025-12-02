import math
def is_invalid(id):
    # any sequence of digits appears twice
    if (len(str(id))) == 1:
        return False
    if len(str(id))==2:
        left = str(id)[0:len(str(id))//2]
        right = str(id)[len(str(id))//2:]
        if (left == right):
            print(left,right)
        return left == right
    else:
        # brute force
        s = str(id)
        # now any two should be len(2+)
        for i in range(0,(len(s)//2)+1):
            index = s[0]
            if i != 0:
                index = s[0:i]
            spl = [item for item in s.split(index) if item]
            if len(spl) != 0:
                continue
            print(spl,s)
            return True
        return False


print(is_invalid(10002))

with open("day2_2.in") as f:
    lines = f.readlines()[0]
    total = 0
    for r in lines.split(','):
        lower = int(r.split('-')[0].strip())
        upper = int(r.split('-')[1].strip())
        for i in range(lower,upper+1):
            if (is_invalid(i)):
                total += i

    print(total)
    print(total == 4174379265)
    print(total < 21932258689)

