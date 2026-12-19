for i in range(5):
    tot = ''

    for j in range(i):
        tot = tot + ' '

    for j in range(9 - 2 * i):
        tot = tot + '*'

    print(tot)

for i in range(3, -1, -1):
    tot = ''

    for j in range(i):
        tot = tot + ' '

    for j in range(2 * (4 - i) + 1):
        tot = tot + '*'

    print(tot)