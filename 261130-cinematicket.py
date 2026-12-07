def genseatsFULL() -> tuple:
    allseats, allseatlist = {}, []
    for i in range(ord('A'), ord('C')+1):
        for j in range(1, 21):
           seat = f'{chr(i)}{str(j)}'
           allseatlist.append(seat)
           allseats[seat] = 0
    return allseats, allseatlist

def genseatdict() -> dict:
    a, b = genseatsFULL()
    return a

def genseatlist() -> list:
    a, b, = genseatsFULL()
    return b

def display(allseats: dict) -> str:
    shown, seatlist = '', genseatlist()
    currentrow = 'A'
    for i in range(len(allseats)):
        seat = seatlist[i]
        if currentrow != seat[0]:
            shown += '\n'
            currentrow = chr(ord(currentrow) +1)
        match allseats[seat]:
            case 0:
                shown += f'{seat.ljust(3)}'
            case 1:
                shown += 'xxx'
    return shown

seatdict = genseatdict()
print(display(seatdict))