from collections import Counter

nums = []
with open('input/day01.txt', 'r') as f:
    nums = list(map(int, f.readlines()))

def part1():
    c = Counter(nums)
    top3 = sorted(c.items(), key= lambda item: -item[1])[:3]
    return top3[0][0] * top3[1][0] * top3[2][0]

def part2():
    c = Counter(nums)
    top3 = sorted(c.items(), key= lambda item: item[1])[:3]
    return top3[0][0] * top3[1][0] * top3[2][0]

p1 = part1()
p2 = part2()

print(f"PART 1: {p1}")
print(f"PART 2: {p2}")