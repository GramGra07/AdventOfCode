import utils
lines = utils.getDay(8, False, "AoC_2026/Day_8/day8_2_demo.in").splitlines()
result = ''
step = 1
seed = lines[0].split('Seed: ')[1]
start = int(lines[1].split('Password start: ')[1])
length = int(lines[2].split('Password length: ')[1])
password = seed
L = len(seed)
def T(n):
    return (n*(n+1))/2
import math
def quad(a,b,c):
    return (-b+math.sqrt(b**2-4*a*c))/(2*a)
start2 = int(T(T((L*11)/L))+ T(L)/L)
steps = int(quad(1,1,-(2*(start2+L))))
print(steps)
for i in range(steps):
    step=i
    password=password + str(password[step-1:(2*step)-1][::-1])
    
    # print(len(password), f"{(len(password)/start)*100:.3f}%")
    # print(len(password), f"{(i/steps)*100:.3f}%")

result = password[start2-1:start2-1+length]
print('IsFeasible',len(result) == length)
print('edebcaac' in password , 'edebcaac'[::-1] in password, password.find('edebcaac'), password.find('edebcaac'[::-1]))
print(result)
utils.assertion(result,8,2,2026)