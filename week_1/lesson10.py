n = int(input('Введите число: '))
res = 0

while n > 0:

    n = n // 10
    res = res + 1

print(f'Количество цифр: {res}')

