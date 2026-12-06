PATTERN = "roygbv"
SEQUENCE = "rvbgyo"

position = 0
prior = 0
steps = 0


curr_pattern = PATTERN

# program = "rybryb"
# program = "vrvbvg"
# program = "groovyyoyo"
# program = "roygbvroygbvroygbv"

program = "goovrrvvrorvyvyovoooyovgoyyovgrvgrgyorggogyyvyvroggrgygogrroyogoyvoyryrorgvogogvvoorgrogrrrggyvgrgovoovroygyrggrvrrrggyvvgyoyyvrrvryovyvrryrryoogrogovrrorrryyorroroovgorgvvgvrrrovgooryoyovgorvvogrvryyrrvgvgrrrygoyrryrrrvgvrvyyovrgvrorygrorgrrygrgoyoryyogrvvgrrygvoovvvyrrrgrrrvororrrorygrvvorrggrygyorovvrrrorvggrrgovgrorovogggooygrrgvvogvorgygorgrvogryrrrrrvvvyvvrgrgrorvoyogogooogrrgvvvvoyroorvvryggvorrryrorygvrryyvorgyorggovrrgororrvgvgoovooyvvvvyoyovogorrrrryovyrroggooorgvgroryrogggryygvygrrvygroyvrgogrvvogrvrgggggrgroogoryvgrvoororgogggvoyvoooyrvgyvgygovgvrygrvrvyryoyrygvgrvvvryvrggrvorvgyyryrroogovrvooryggvooyvrvrorvvgggyvogorgrrrroyovrrgrrooovovvrogrooyrgoovgvrrgorovgogvoggrorrorrovyggyorrrorrvrryrgorrroyorgrvryogovgvroovvrygvyvrrgrorroggvovooorrgyvgogyrooovyroyrrooyrgvgvoorogrvyvoyygorrrvorroroggrrovvrvrvrrgrorrrgyrygogvyrvrorovyvyrryrvryvrrrgggygrovvrroyvvyyoorvvvvogoyogvoogrrvggyrvgyrooorrrgovvgvyygorgrrvgrrryvrvroororyrorvyrvyvroorvgroor"

mod = ""

while SEQUENCE:
    target = SEQUENCE[0]
    SEQUENCE = SEQUENCE[1:]

    for item in program:
        if item == target:
            mod += item

for char in mod:
    position = PATTERN.find(char)
    if position > prior:
        steps += position - prior
    else:
        remainder = len(PATTERN) - prior
        steps += (position + remainder)

    prior = position

print(f"steps taken: {steps}")