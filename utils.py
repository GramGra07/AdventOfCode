from colorama import init,Fore,Style
import aoc_lube
import datetime
init(autoreset=True)
def assertion(number,day,part,year):
    out = f'AoC_{year}/Day_{day}/day{day}_{part}_assert.out'
    inf = f'AoC_{year}/Day_{day}/day{day}_{part}_ans.in'
    target = None
    with open (inf,"r")as f:
        line = f.readline()
        if line:
            target = line
    isEqual = number == target
    status = '!=' if not isEqual else '=='
    # color = Fore.GREEN if (isEqual and isInt) else Fore.RED
    result = 'Pass' if isEqual else 'Fail'
    with open(out, "w") as f:
        print(f'[{result}] {number} {status} {target}',file=f)

def getDay(day,useDemo = False,demo=''):
    if demo and useDemo:
        with open(demo,'r') as f:
            return f.read()
    return aoc_lube.fetch(datetime.date.today().year, day)

def countdown(day):
    return aoc_lube.fetch(datetime.date.today().year, day)