ch = int(input('Введите число: '))
total = 0
while ch != 0:
    total = total + ch
    ch = int(input('Введите число: '))
print(f'Сумма: {total}')
