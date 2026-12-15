try:
    od = int(input('Скажи число 1: '))
    dva = int(input('Скажи число 2: '))
    otv = od / dva
    print (otv)
except ValueError:
    print('Тут должны быть числа)')
except ZeroDivisionError:
    print (f'Число {dva} не должно быть ровно нулю')