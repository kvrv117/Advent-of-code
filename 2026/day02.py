from collections import Counter

dists = 'roygbv'
path = ''

with open('input/day02.txt', 'r') as f:
    path = f.readline()

def part1():
    result = 0
    pos = 0
    for c in path:
        dest = dists.index(c)
        result += get_dist(pos, dest)
        pos = dest
    return result

def get_dist(pos, dest):
    if dest > pos:
        return dest - pos
    else:
        return 6 - (pos - dest)

def part2():
    poses = Counter(path)
    result = 0
    pos = 0

    while len(poses.keys()) > 0:
        dest = pos
        while dists[dest] not in poses:
            dest -= 1
            if dest < 0:
                dest += len(dists)

        result += get_dist(pos, dest) + len(dists) * (poses.pop(dists[dest]) - 1)
        pos = dest
    return result

p1 = part1()
p2 = part2()

print(f"PART 1: {p1}")
print(f"PART 2: {p2}")