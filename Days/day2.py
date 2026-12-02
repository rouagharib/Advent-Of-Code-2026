path = r'C:\Users\ghjes\Downloads\advent of code 2006\inputs\input2.txt'

with open(path, 'r') as f:
    program = f.read().strip()

pattern = 'roygbv'
pos = 0          
total = 0

for c in program:
    target = pattern.index(c)
    d = (target - pos) % 6
    if d == 0:
        d = 6   
    total += d
    pos = target

print("the result is:", total)