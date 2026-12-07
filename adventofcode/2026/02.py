from collections import Counter

c, dist = 0, 0
ctot = 'roygbv'
with open("adventofcode/2026/02.txt") as f:
    unpcode = list(f.read())

bydis = ctot[0] + ctot[:0:-1]
prog = unpcode[0]
waypc = Counter(prog)
code = ''.join(col * ctot[col] for col in bydis)

for i in code:
    cur = ctot.index(i)
    dcur  = (cur - c) %6
    if dcur == 0:
        dcur = 6
    dist += dcur
    c = cur
print(dist)