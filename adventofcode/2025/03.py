def firsthighest(n: list) -> int:
    '''finds highest value, returns index of first occurance'''
    for i in range(9, 1, -1):
        if str(i) in n:
            highest = n.index(str(i))
            break
    return highest
# assign file contents to {banks}
with open("adventofcode/2025/03.txt") as f:
    banks = [list(x) for x in f.read().split()]
# initialise {total} value for 
total = 0
for bank in banks:
    totalofone = ''    
    nwouttop = bank[:-11]
    highest = firsthighest(nwouttop)
    totalofone += str(nwouttop[highest])

    for k in range(10, 0, -1):
        nwoutprev = bank
        for i in range(highest+1):
            nwoutprev.pop(0)
        
        if k == 0: break

        nwout = nwoutprev[:(-k)]
        print(nwout)
        highest = firsthighest(nwout)
        totalofone += str(nwout[highest])

    sechighest = firsthighest(nwoutprev)
    totalofone += str(nwoutprev[sechighest])

    total += totalofone
    
print(total)