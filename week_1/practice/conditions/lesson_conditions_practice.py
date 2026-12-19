age = int(input('Введите свой возраст: '))
ticket = input('У вас есть билет? ').lower()
if age >= 18 and (ticket == 'да'):
    print('Вход разрешен.')
else:
    print('Вход запрещен.')