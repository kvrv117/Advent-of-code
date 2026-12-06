from collections import deque
import math

graph = {}

with open('input/day06.txt', 'r') as f:
    for line in f.readlines():
        line = line.strip()
        parts = line.split('-')
        dests = parts[1].split(',')

        if parts[0] not in graph:
            graph[parts[0]] = set()
        for d in dests:
            if d not in graph:
                graph[d] = set()
        
        graph[parts[0]].update(dests)
        for d in dests:
            graph[d].add(parts[0])

def part1():
    corners = []
    for c in graph.keys():
        if len(graph[c]) == 2:
            corners.append(c)

    d1 = bfs(corners[0])
    d2 = bfs(corners[1])
    d3 = bfs(corners[2])
    for k in graph.keys():
        if d1[k] == d2[k] and d2[k] == d3[k]:
            return k
    return -1

def part2():
    p1 = (47, 30)
    p2 = (29, 59)
    p3 = (56, 35)

    desired = '2026'
    d1 = bfs('1')[desired]
    d2 = bfs('2')[desired]
    d3 = bfs('3')[desired]

    def dist(x1, y1, x2, y2):
        return abs(x2 - x1) + abs(y2 - y1)
    
    for x in range(100):
        for y in range(100):
            if dist(x, y, p1[0], p1[1]) == d1 and dist(x, y, p2[0], p2[1]) == d2\
                 and dist(x, y, p3[0], p3[1]) == d3:
                return f'{x},{y}'

def bfs(start):
    dists = {}
    for k in graph.keys():
        dists[k] = math.inf
    q = deque()

    q.append((start, 0))
    while len(q) > 0:
        k, l = q.popleft()
        if l < dists[k]:
            dists[k] = l
            for nk in graph[k]:
                q.append((nk, l + 1))

    return dists

p1 = part1()
p2 = part2()

print(f'PART 1: {p1}')
print(f'PART 2: {p2}')