age = int(input('Введите свой возраст: '))
ab = input('У вас есть абонимент? ').lower()
zb = input('Были ли вы заблокированы? ').lower()
if age < 0 or age > 120:
    print('Некорректный возраст. ')
elif zb == 'да':
    print('Доступ запрещен. ')
elif age >= 18 and ab == 'да':
    print('Доступ разрешен. ')
else:
    print('Доступ запрещен.')