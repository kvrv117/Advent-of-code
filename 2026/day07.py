
inp = {}
points = set()


def add(k, v):
    if k not in inp:
        inp[k] = []
    inp[k].append(v)


with open('input/day07.txt', 'r') as f:
    for l in f.readlines():
        line = l.strip()

        if 'is at' in line:
            parts = line.split(' is at ')
            cords = parts[1].split(',')

            add(parts[0], ('cords', int(cords[0]), int(cords[1])))
            points.add(parts[0])

        elif 'from' in line:
            parts = line.replace('from', 'is').split(' is ')
            cords = parts[1].split(',')

            add(parts[0], ('from', int(cords[0]), int(cords[1]), parts[2]))

            points.add(parts[0])
            points.add(parts[2])

        elif 'between' in line:
            parts = line.replace('is between', 'and').split(' and ')

            add(parts[0], ('btw', parts[1], parts[2]))

            points.add(parts[0])
            points.add(parts[1])
            points.add(parts[2])


def gauss(system):
    m = [row[:] for row in system]

    n = len(m)
    cols = len(m[0]) - 1

    row = 0
    pivots = []

    for col in range(cols):
        if row >= n:
            break

        j = max(range(row, n), key=lambda k: abs(m[k][col]))

        if abs(m[j][col]) < 1e-10:
            continue

        m[row], m[j] = m[j], m[row]

        div = m[row][col]

        for k in range(col, cols + 1):
            m[row][k] /= div

        for j in range(row + 1, n):
            c = m[j][col]

            if abs(c) < 1e-10:
                continue

            for k in range(col, cols + 1):
                m[j][k] -= c * m[row][k]

        pivots.append(col)
        row += 1

    # Check for inconsistent equations
    for i in range(row, n):
        if all(abs(m[i][j]) < 1e-10 for j in range(cols)):
            if abs(m[i][-1]) > 1e-10:
                raise ValueError('No solution')

    # Back substitution
    ans = [0] * cols

    for i in range(len(pivots) - 1, -1, -1):
        col = pivots[i]

        ans[col] = m[i][-1]

        for j in range(col + 1, cols):
            ans[col] -= m[i][j] * ans[j]

    return ans


def part2():
    ids = {p: i for i, p in enumerate(sorted(points))}
    n = len(ids)

    mx = []
    my = []

    for p in inp:
        for line in inp[p]:
            eq = [0] * n
            b = [0, 0]

            t = line[0]

            if t == 'cords':
                eq[ids[p]] = 1
                b = [line[1], line[2]]

            elif t == 'from':
                eq[ids[p]] = 1
                eq[ids[line[3]]] -= 1

                b = [line[1], line[2]]

            elif t == 'btw':
                eq[ids[p]] = 2
                eq[ids[line[1]]] -= 1
                eq[ids[line[2]]] -= 1

            mx.append(eq + [b[0]])
            my.append(eq + [b[1]])

    solvedx = gauss(mx)
    solvedy = gauss(my)

    i = ids['X']

    x = solvedx[i]
    y = solvedy[i]

    return f'{round(x)},{round(y)}'


def get_cord(p, was=None):
    if was is None:
        was = set()

    if p in was:
        return False

    was.add(p)

    for line in inp[p]:
        t = line[0]

        if t == 'cords':
            return (line[1], line[2])

        elif t == 'from':
            c = get_cord(line[3], was.copy())

            if c:
                return (c[0] + line[1], c[1] + line[2])

        elif t == 'btw':
            c1 = get_cord(line[1], was.copy())
            c2 = get_cord(line[2], was.copy())

            if c1 and c2:
                return (
                    (c1[0] + c2[0]) // 2,
                    (c1[1] + c2[1]) // 2
                )

    return False


def part1():
    cords = get_cord('SHOVEL')
    return f'{cords[0]},{cords[1]}'


p1 = part1()
p2 = part2()

print(f'PART 1: {p1}')
print(f'PART 2: {p2}')