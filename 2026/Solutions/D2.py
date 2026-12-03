instructions_source = open("2026/Inputs/D2.txt")

instructions = instructions_source.read()
order = 'roygbv'
distance = 0
place = 'r'

counts = {}
distances = [6, 1, 2, 3, 4, 5]

def update_dis(place): # Update the distances
    for i in range(0, len(distances)):
        dis = (i - order.index(place)) % 6
        if dis == 0: dis = 6

        distances[i] = dis

for i in order: # Just get numbers of instructions
    counts[i] = instructions.count(i)

while(any(counts.values())):
    update_dis(place)
    for dis in range (6, 0, -1):
        instr = order[distances.index(dis)] # Which instruction has this distance?

        if (counts[instr]) == 0:
            continue
        else:
            distance = distance + dis
            counts[instr] = counts[instr] - 1
            place = instr
            break

print(distance)

'''
Game Plan:
- Find the highest distance we can go at one time
- Make sure we have that instruction
- Go that distance
- Update distances
'''

'''
# Part 1
for instruction in instructions:
    #print(f"Place: {place}, Instruction: {instruction}")

    step = ((order.index(instruction) - order.index(place)) % 6)
    if step == 0:
        step = step + 6

    #print(step)
    distance = distance + step
    place = instruction

print(distance)
'''

instructions_source.close()