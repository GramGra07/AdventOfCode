import utils

lines = utils.getDay(6, False, 'day6_1_demo.in').splitlines()
n = len(lines) - 1  # last row is operator
width = max(len(l) for l in lines)
lines = [l.ljust(width) for l in lines]

sep = [all(line[i] == ' ' for line in lines) for i in range(width)]

ranges = []
i = 0
while i < width:
    if sep[i]:
        i += 1
        continue
    j = i
    while j < width and not sep[j]:
        j += 1
    ranges.append((i, j))  # [i, j)
    i = j

total = 0
for left, right in ranges:
    op_col = None
    op_char = None
    for c in range(left, right):
        ch = lines[n][c]
        if ch in '+*':
            op_col = c
            op_char = ch
            break

    nums = []
    for c in range(right - 1, left - 1, -1):
        col_chars = [lines[r][c] for r in range(n)]
        digits = ''.join(ch for ch in col_chars if ch.isdigit())
        if digits != '':
            nums.append(int(digits))

    if not nums:
        continue

    if op_char == '+':
        total += sum(nums)
    else:
        prod = 1
        for v in nums:
            prod *= v
        total += prod

print(total)


utils.assertion(total, 3263827, 'demo')
utils.assertion(total, 14914413642261, 'past')
utils.assertion(total, 523711, 'past')
utils.assertion(total, 11299263623062, 'past')