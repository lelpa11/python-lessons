secret = 7
ch = int(input('Введите число: '))

while ch != secret:

    if ch > secret:
        print('Меньше')

    elif ch < secret:
        print('Больше')

    ch = int(input('Ты не угадал впиши другое: '))

print('Ты угадал!')