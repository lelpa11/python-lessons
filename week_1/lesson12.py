n = int(input('Введите число: '))
num = 1
even = 0
odd = 0
while num <= n:

    if num % 2 == 0:
        print(f'{num} - Четное')
        even = even + 1
    else:
        print(f'{num} - Нечетное')
        odd = odd + 1
    num = num + 1

print(f'Четные: {even}')
print(f'Нечетные: {odd}')