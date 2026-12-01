from collections import Counter

# items = []

# with open("Day01/prod.data") as file:
with open("Day01/test.data") as file:
    items = [line.rstrip("\n") for line in file]

counts = Counter(items)

# print output

# convert to standard dict
target = dict(counts.most_common(3))

# convert to list and multiply
top3 = target.keys()
total = 1
for item in top3:
    total *= int(item)

print(total)

