# Setup
id_source = open("2026/Inputs/D1.txt")
ids = id_source.read().split()
for x in range (0, len(ids)):
    ids[x] = int(ids[x])

# Vars
seen = []
counts = []

# Count
for id in ids:
    if id in seen:
        pass
    else:
        counts.append([id, ids.count(id)])
        seen.append(id)

# Sort
counts.sort(key=lambda x: x[1]) # Set reverse to true for Part 1 solution

# Result
top = counts[0][0] * counts[1][0] * counts[2][0]
print(top)

id_source.close()