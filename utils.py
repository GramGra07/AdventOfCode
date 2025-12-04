from colorama import init,Fore,Style
import aoc_lube
import datetime
init(autoreset=True)
def assertion(number,target, targetName):
    isInt = isinstance(number,int)
    isEqual = number == target
    color = Fore.GREEN if (isEqual and isInt) else Fore.RED
    print(f'{color}Is Number {isInt}; {targetName}: {isEqual}{Style.RESET_ALL}')

def getDay(day,useDemo = False,demo=''):
    if demo and useDemo:
        with open(demo,'r') as f:
            return f.read()
    return aoc_lube.fetch(datetime.date.today().year, day)
