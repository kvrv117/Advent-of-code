
field = []

with open('input/day03.txt', 'r') as f:
    field = [l.strip() for l in f.readlines()]

def part1():
    result = 0
    for i in range(len(field)):
        for j in range(len(field[i]) - 1):
            if field[i][j] == '#':
                for k in range(j + 1, len(field[i])):
                    if field[i][k] == '#':
                        dist = k - j
                        if check_square(j, i, dist):
                            result += 1
    return result

def part2():
    result = 0
    trees = []
    for i in range(len(field)):
        for j in range(len(field[i])):
            if field[i][j] == '#':
                trees.append((j, i))

    for i in range(len(trees) - 1):
        for j in range(i + 1, len(trees)):
            dx = trees[j][0] - trees[i][0]
            dy = trees[j][1] - trees[i][1]
            if check_square_rotated(trees[i][0], trees[i][1], dx, dy):
                result += 1

    return int(result/2)

def check_square(x, y, a):
    if x + a >= len(field[y]) or y + a >= len(field):
        return False
    return set([field[y][x], field[y + a][x], field[y][x + a], field[y + a][x + a]]) == {'#'}

def check_square_rotated(x, y, dx, dy):
    points = [(x, y), (x + dx, y + dy), (x + dx - dy, y + dy + dx), (x - dy, y + dx)]
    result = set()
    for p in points:
        if not (0 <= p[0] < len(field[0]) and 0 <= p[1] < len(field)):
            return False
        result.add(field[p[1]][p[0]])
    return result == {'#'}

p1 = part1()
p2 = part2()

print(f'PART 1: {p1}')
print(f'PART 2: {p2}')