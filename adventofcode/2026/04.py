def min_instructions(barcode: str) -> int:
    n = len(barcode)
    for k in range(1, n + 1):
        slots: dict[int, str] = {}
        valid = True

        for i, ch in enumerate(barcode):
            if ch == "?":
                continue
            slot = i % k
            if slot in slots and slots[slot] != ch:
                valid = False
                break
            slots[slot] = ch
        if valid:
            return k
    return n

with open("adventofcode/2026/04.txt") as f:
    lines = f.read().splitlines()

total = sum(min_instructions(line) for line in lines if line.strip())
print(total)

giant_barcode = "".join(line.strip() for line in lines)
print(min_instructions(giant_barcode))