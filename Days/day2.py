def distance(program):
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
    return total
def max_robot_distance(program):
    colors = 'roygbv'

    # 1. count the cards of each color
    cards = {}
    for c in colors:
        cards[c] = program.count(c)

    position = 0     # the robot starts on r (spot 0 on the clock)
    total = 0

    # 2. play one card per instruction
    for _ in range(len(program)):
        best_steps = 0
        best_color = None

        # look at every color that still has cards
        for c in colors:
            if cards[c] > 0:
                steps = (colors.index(c) - position) % 6
                if steps == 0:
                    steps = 6
                if steps > best_steps:
                    best_steps = steps
                    best_color = c

        # 3. take the best card
        total += best_steps
        cards[best_color] -= 1
        position = colors.index(best_color)

    return total

path = r'C:\Users\ghjes\Downloads\advent of code 2006\inputs\input2.txt'

with open(path, 'r') as f:
    program = f.read().strip()
print("the result is:", distance(program))
print("the result is:", max_robot_distance(program))

