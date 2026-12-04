path = r'C:\Users\ghjes\Downloads\advent of code 2026\inputs\input3.txt'
with open(path, "r") as file:
    lines = [line.rstrip("\n") for line in file]

rows = len(lines)
cols = len(lines[0])

squares = 0
for i in range(rows):
    for j in range(cols):
        if lines[i][j] == '#':
            for k in range(j + 1, cols):       # scan right for the next '#'
                if lines[i][k] == '#':
                    side = k - j
                    if (i + side < rows
                            and lines[i + side][j] == '#'
                            and lines[i + side][k] == '#'):
                        squares += 1
                    


points = {(i, j) for i in range(rows) for j in range(cols) if lines[i][j] == '#'}

def any_rotation():
    count = 0
    for (a, b) in points:
        for (c, d) in points:
            if (a, b) == (c, d):
                continue
            dr, dc = c - a, d - b             
            if (c - dc, d + dr) in points and (a - dc, b + dr) in points:
                count += 1
    return count // 4                          


print("Axis-aligned squares:", squares)
print("Squares at any rotation:", any_rotation())