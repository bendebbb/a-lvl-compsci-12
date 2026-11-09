# Incomplete code (outdated)
# For Zombie Dice game
# Full code with Matthew

from random import randint
def diceroll() -> int:
    '''returns random integer 3-6'''
    val = randint(1, 6)
    if val <= 2:
        diceroll()
    return(val)

def grabroll() -> int:
    '''selects 3 dice, returns: shots, brains'''
    roll, s, b = 0, 0, 0
    for i in range(3):
        colour = randint(1, 13)
        if colour <= 3: #red
            roll = diceroll()
            if roll <= 5:
                s += 1
            else: b += 1
        elif colour <= 7: #yellow
            roll = diceroll()
            if roll <= 4:
                s += 1
            else: b += 1
        else: #green
            roll = diceroll()
            if roll <= 3:
                s += 1
            else: b += 1
    return(s, b)

