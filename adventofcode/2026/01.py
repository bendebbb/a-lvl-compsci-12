from collections import Counter
with open("adventofcode/2026/01.txt") as f:
    ids = [int(x) for x in f.read().split()]
#ids = 57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76
bot1 = Counter(ids).most_common()[-1]
bot2 = Counter(ids).most_common()[-2]
bot3 = Counter(ids).most_common()[-3]
answer = bot1[0] * bot2[0] * bot3[0]
print(answer)