ch = int(input('Введите число: '))
plus = 0
minus = 0
while ch != 0:
    if ch < 0:
        minus = minus + 1
    elif ch > 0:
        plus = plus + 1
    ch = int(input('Введите число: '))
print(f'Положительные: {plus}')
print(f'Отрицательные: {minus}')
