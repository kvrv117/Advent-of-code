
codes = []

with open('input/day04.txt', 'r') as f:
    codes = [l.strip() for l in f.readlines()]

def part1(codes):
    result = 0

    for code in codes:
        fixed = []

        for i, c in enumerate(code):
            if c != '?':
                fixed.append((c, i))

        best_length = 1
        for length in range(1, len(code) + 1):
            best_length = length
            instr = [''] * length
            for f in fixed:
                instr_pos = f[1] % length
                if instr[instr_pos] != '' and instr[instr_pos] != f[0]:
                    break
                instr[instr_pos] = f[0]
            else:
                break
        
        result += best_length

    return result

def part2(codes):
    return part1(codes)

p1 = part1(codes)
p2 = part2([''.join(codes)])

print(f"PART 1: {p1}")
print(f"PART 2: {p2}")