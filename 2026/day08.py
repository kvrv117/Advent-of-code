import math

seed = ''
start = 0
length = 0

with open('input/day08.txt', 'r') as f:
    seed   = f.readline().strip().split()[-1]
    start  = int(f.readline().strip().split()[-1])
    length = int(f.readline().strip().split()[-1])

def part1():
    s = seed
    n = 1
    while len(s) < start + length:
        s += s[n - 1:2 * n - 1][::-1]
        n += 1
    return s[start - 1: start - 1 + length]

def part2():
    strt = start + 100000000000000
    s = ''
    for i in range(length):
        s += get_char(strt - 1 + i)
    return s

def get_char(i):
    if i < len(seed):
        return seed[i]
    D = 1 + 8 * (i + 1 - len(seed))
    n = math.ceil((-1 + math.sqrt(D))/2)

    l = len(seed) + int((n * (n + 1))/2)
    n_i = l - 1 - i

    return get_char(n - 1 + n_i)

p1 = part1()
p2 = part2()

print(f'PART 1: {p1}')
print(f'PART 2: {p2}')