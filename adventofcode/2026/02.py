from collections import Counter

CYCLE = "roygbv"


def step_distance(current_color: str, target_color: str) -> int:
    start = CYCLE.index(current_color)
    for step in range(1, len(CYCLE) + 1):
        if CYCLE[(start + step) % len(CYCLE)] == target_color:
            return step
    return 0

with open("adventofcode/2026/02.txt") as f:
    program = f.read()

counts = Counter(program)
pos = "r"
total = 0

for _ in range(len(program)):
    best_color = max(
        (c for c, n in counts.items() if n > 0),
        key=lambda c: step_distance(pos, c),
        )
    total += step_distance(pos, best_color)
    counts[best_color] -= 1
    pos = best_color

print(total)

