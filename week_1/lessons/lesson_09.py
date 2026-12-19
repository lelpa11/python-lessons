n = int(input('Введите число: '))
result = 0

while n > 0:

    last = n % 10
    result = result * 10 + last
    n = n // 10

print(f'Перевенутое число: {result}')