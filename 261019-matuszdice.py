def roll(shots, brains, player, active):
    rolls = grabroll()
        shots += rolls[0]
        brains += rolls[1]
        if shots >= 3:
            typewriter(f"You have {shots} shots! All your brains are lost...")
            brains = 0
            typewriter(f"Player {player}'s turn has ended!")
            active = False
            return brains
        time.sleep(1)

def turn(player):
    import time
    typewriter(f"It is now Player {player}'s turn!")
    shots, brains, active = 0, 0, True
    while active:
        typewriter(f"Do you want to roll? (Y/N)")
        roll_choice = input()
        match roll_choice.upper():
            case 'Y':
                roll(shots, brains, player, active)
            case 'N':
                typewriter(f"Player {player}'s turn has ended!")
                time.sleep(1)
                active = False
                return brains
        typewriter(f"You have {shots} shots!")
    return brains

 