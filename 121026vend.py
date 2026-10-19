# Incomplete code
# For a Vending Machine
# Full code with Matthew
# Checks in seperate check function
# Replace <print()> with <typewriter()>

def get_drink_choice() -> int:
    '''Should be called in get_drink_price'''
    inp = input('Select choice with a letter and number: ')
    for i in range(4):
        if inp.upper() == f'A{i}':
            return 10+i
        if inp.upper() == f'B{i}':
            return 20+i
        if inp.upper() == f'C{i}':
            return 30+i
        if inp.upper() == f'D{i}':
            return 40+i

def get_drink_price() -> float:
    '''Should be called in get_payment'''
    choice = get_drink_choice()
    if choice < 15:
        return 0.95
    if choice < 25:
        return 1.15
    if choice < 35:
        return 0.75
    if choice < 45:
        return 0.75

def get_payment() -> str:
    price, cash = get_drink_price(), 0
    while cash < price:
        price -= cash
        cash = float(input(f'Due to pay £{price:.2f}\nInsert coins or cash: '))
        bills = [0.05, 0.1, 0.2, 0.5, 1, 2, 5, 10]
        if cash not in bills:
            print('Payment not accepted\nPlease try a valid coin or bill.')
            cash = 0
    price -= cash
    if price < 0:
        print(f'Your change is £{- price:.2f}')

get_payment()