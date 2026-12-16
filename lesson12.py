while True:
    print('\n--- MENU ---')
    print('1. Сложить два числа')
    print('2. Выход')

    choice = input('Выбери действие (1 или 2): ')

    if choice == '2':
        print('Пока!')
        break
    elif choice == '1':
        try:
            a = int(input('Первое число: '))
            b = int(input('Второе число: '))
            answ = a + b
            print(answ)
        except ValueError:
            print('Ошибка! Нужно вводить только числа.')

    else:
        print('Не такого пункта, введи 1 или 2.')