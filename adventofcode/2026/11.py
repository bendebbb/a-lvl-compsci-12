def realValue(value: str, acc: int) -> int:
    return acc if value == "acc" else int(value)

def workOut(val1: int, operator: str, val2: int) -> int:
    match operator:
        case '+':
            return val1 + val2
        case '-':
            return val1 - val2
        case _:
            raise ValueError(f"Unknown operator: {operator}")

def runProgram(start_acc: int, lines: list[str]) -> int:
    acc = start_acc
    for command in lines:
        code = command.split()
        value1 = realValue(code[2], acc)
        value2 = realValue(code[4], acc)

        if len(code) == 5:
            acc = workOut(value1, code[3], value2)
        else:
            comparisonValue = realValue(code[8], acc)
            lhs = realValue(code[6], acc)
            match code[7]:
                case ">":
                    if lhs > comparisonValue:
                        acc = workOut(value1, code[3], value2)
                case "<":
                    if lhs < comparisonValue:
                        acc = workOut(value1, code[3], value2)
    return acc


with open("adventofcode/2026/11.txt") as f:
    lines = [line for line in f.read().splitlines() if line.strip()]

print(runProgram(2026, lines))

count = 0
for x in list(range(-30000000, -12000000)) + list(range(20000000, 30000000)):
    if runProgram(x, lines) == 2026:
        print(x)
        count += 1
print(count)