first = float(input('Введите первое число: '))
mat = input('Введите математический оператор(*, /, +, -): ')
vt = float(input('Введите второе число: '))
if mat == '*':
    print(first * vt)
elif mat == '/':
    if vt == 0:
        print('На ноль делить нельзя')
    else:
        print( first / vt)
elif mat == '+':
    print(first + vt)
elif mat == '-':
    print(first - vt)
else:
    print('Неизвестный оператор')
