n = int(input('Введите число: '))
tot = 1
final = 1
while tot <= n:
    final = final * tot
    tot = tot + 1
print(f'Результат: {final}')
