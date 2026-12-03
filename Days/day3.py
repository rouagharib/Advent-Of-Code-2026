path = r'C:\Users\ghjes\Downloads\advent of code 2006\inputs\input3.txt'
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
                    

print(squares)