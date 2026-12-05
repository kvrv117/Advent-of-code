import sys

sys.setrecursionlimit(10 ** 9)

buttons = []

with open('input/day05.txt', 'r') as f:
    buttons = f.readline().strip().split(' ')

def part1():
    nums = set()
    for b1 in buttons:
        for b2 in buttons:
            for b3 in buttons:
                nums.add(push_button(push_button(push_button(0, b1), b2), b3))

    return sum(nums)

def part2():
    was_called = set([0])
    return sum(dfs(0))


was_called = set()

def dfs(A):
    if len(str(A)) >= 5:
        return {0}
    
    nums = set()
    for b in buttons:
        pushed = push_button(A, b)
        if pushed not in was_called and len(str(pushed)) < 5:
            nums.add(pushed)
            was_called.add(pushed)
            nums.update(dfs(pushed))

    return nums

def push_button(A, button):
    if button == '[bksp]':
        if len(str(A)) == 1:
            return 0
        else:
            return int(str(A)[:-1])
    elif button == '[oct]':
        return int(oct(A)[2:])
    elif button[1] == '*':
        return A * int(button[2:-1])
    elif button[1] == '/':
        return int(A / int(button[2:-1]))
    elif '->' in button:
        parts = button.split('->')
        fr = parts[0][1:]
        to = parts[1][:-1]
        return int(str(A).replace(fr, to))
    else:
        return int(str(A) + button[1:-1])

p1 = part1()
p2 = part2()

print(f'PART 1: {p1}')
print(f'PART 2: {p2}')