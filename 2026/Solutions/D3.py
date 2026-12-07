map_source = open("2026/Inputs/D3.txt")

# Create a representation of the grid
grid = []
for line in map_source:
    grid.append(list(line.strip()))

# Find the location of all the hashes
hashes = []
for i in range(0, len(grid)):
    matches = [j for j, x in enumerate(grid[i]) if x == '#']
    if len(matches):
        for k in matches:
            hashes.append((k, i))
    else:
        continue

boxes = 0

'''
# Find regular squares
for hash in hashes:
    # print(hash, "~")
    
    below = [x for x in hashes if (hash[0] == x[0] and hash[1] < x[1])]
    across = [x for x in hashes if (hash[1] == x[1] and hash[0] < x[0])]

    #print(across)
    #print(below)

    across_idx = 0
    below_idx = 0

    for a in across:
        across_idx = a[0]
        for b in below:
            below_idx = b[1]
            if (across_idx, below_idx) in hashes and (across_idx - hash[0] == below_idx - hash[1]):
                # print(hash, a, (across_idx, below_idx), b) # Use to check square coordinates
                # print(across_idx - hash[0], below_idx - hash[1]) # Use to check square length
                boxes = boxes + 1
            else:
                continue
# That was it for part 1 --
'''

# Find parallelograms
quads = []

for hash in hashes:
    # print(hash, "~")

    candidates = []
    for h in hashes:
        if h[1] > hash[1] and h[0] >= hash[0]:
            candidates.append(h)
    # print(hash, candidates)

    for candidate in candidates:
        # print (hash, candidate)
        gots = [hash, candidate, None, None]
        change = (candidate[0] - hash[0], candidate[1] - hash[1])
        # print(f"Hash: {hash}, Mark: {candidate}, Change: {change}")

        third = (hash[0] - change[1], hash[1] + change[0])
        if (third in hashes): # Rotate path change (x, y) -> (y, -x)
            gots[2] = third
            fourth = (third[0] + change[0], third[1] + change[1])
            if (fourth in hashes):
                gots[3] = fourth
                gots.sort()
                # print(gots)
                if gots in quads: # extra to handle duplicates
                    continue
                else:
                    boxes = boxes + 1
                    quads.append(gots)
            else:
                continue
        else:
            continue

print(boxes)


map_source.close()