import utils
lines = utils.getDay(8, False, "AoC_2026/Day_8/day8_1_demo.in").splitlines()
result = ''
step = 1
seed = lines[0].split('Seed: ')[1]
start = int(lines[1].split('Password start: ')[1])
length = int(lines[2].split('Password length: ')[1])
password = seed
while len(password)< start+length:
    password=password + str(password[step-1:(2*step)-1][::-1])
    
    step+=1
print (step)
result = password[start-1:start-1+length]

print(result)
utils.assertion(result,8,1,2026)