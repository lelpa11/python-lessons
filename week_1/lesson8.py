for i in range(5):
    tot = ''
    for j in range(i):
        tot += ' '
    for j in range(5 - i):
        tot += '*'
    print(tot)