dial, c, nilc = 50, 0, 0
with open('adventofcode/2501.txt') as f:
    while c < 4446:
        buf = f.readline().replace('\n', '')
        if buf == "":
            break
        if len(buf) == 2:
            n = buf[1]
        if len(buf) == 3:
            n = buf[1] + buf[2]
        if len(buf) == 4:
            n = buf[1] + buf[2] + buf[3]
        if buf[0] == 'L':
            n =  - int(n) 
        if buf[0] == 'R':
            n = int(n) 
        if dial == 0:
            nilc -= 1
        dial += n
        while dial < 0 or dial > 99:
            if dial > 99:
                dial -= 100
            if dial < 0:
                dial += 100
            if dial != 0:
                nilc += 1
        if dial == 0:
            nilc += 1
        c += 1
print(nilc)