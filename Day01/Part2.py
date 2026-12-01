from collections import Counter

# items = []

with open("Day01/prod.data") as file:
# with open("Day01/test.data") as file:
    items = [line.rstrip("\n") for line in file]

counts = Counter(items)

# convert to standard dict
target = dict(counts.most_common()[:-4:-1])
print(target)

# convert to list and multiply
bot3 = target.keys()
total = 1
for item in bot3:
    total *= int(item)

print(total)

