n = int(input('Введите число: '))
cl = 0

while n > 0:

    n = n // 10
    cl = cl + 1

print(f'Количество цифр: {cl}')