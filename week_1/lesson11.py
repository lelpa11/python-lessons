n = int(input('Введите число: '))
final = 0

while n > 0:

    re = n % 10
    final = final + re
    n = n // 10
    

print(f'Сумма цифр: {final}')
