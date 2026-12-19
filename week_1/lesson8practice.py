for i in range(5):
    tot = ''

    for j in range(4 - i):
        tot = tot + ' '

    for j in range(2 * i + 1):
        tot = tot + '*'

    print(tot)
for i in range(4, 0, -1):
    tot = ' '

    for j in range(4 - i):
        tot = tot + ' '

    for j in range(2 * i - 1):
        tot = tot + '*'

    print(tot)

    