with open("adventofcode/2026/03.txt") as f:
    grid = f.read().splitlines()

treeposlist = []
for currentrow, row in enumerate(grid):
    for i, char in enumerate(row):
        if char == "#":
            treeposlist.append((currentrow, i))
trees = set(treeposlist)

max_d = max(len(row) for row in grid)
squarecount = 0

for r1, c1 in trees:
    for r2, c2 in trees:
        if (r1, c1) == (r2, c2):
            continue
        dr, dc = r2 - r1, c2 - c1
        corner3 = (r1 - dc, c1 + dr )
        corner4 = (r2 - dc, c2 + dr)

        if corner3 in trees and corner4 in trees:
            squarecount += 1
#    for d in range(1, max_d):
#        r2, c2 = r1 + d, c1 + d
#        if (r1, c2) in trees and (r2, c1) in trees and (r2, c2) in trees:
#            squarecount += 1



            
print(squarecount // 4)