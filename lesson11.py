while True:
    try:
        od = int(input('Скажи число 1: '))
        dva = int(input('Скажи число 2: '))
        otv = od * dva
        print(otv)
        break
    except ValueError:
        print('Тут должны быть числа)')
print ('Счет окончен!')