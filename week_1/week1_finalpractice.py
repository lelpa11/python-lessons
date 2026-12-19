n = int(input('Введите число: '))
num = 1
odd = 0
even = 0
while num <= n:

    if num % 2 == 0:
        print(f'{num} - Четное')
        even = even + num
    else:
        print(f'{num} - Нечетное')
        odd = odd + 1
    num = num + 1

print(f'Сумма четных: {even}')
print(f'Сумма нечетных: {odd}')