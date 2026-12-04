PATTERN = "roygbv"

position = 0
prior = 0
steps = 0

# program = "obbvb"
# program = "roygbv"
# program = "vbgyor"
# program = "vvvvvv"

with open("Day02/prod.data") as file:
    program = file.read()

for char in program:
    position = PATTERN.find(char)
    if position > prior:
        steps += position - prior
    else:
        remainder = len(PATTERN) - prior
        steps += (position + remainder)

    prior = position

print(f"steps taken: {steps}")
