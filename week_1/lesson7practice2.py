hp = 3
passw = input('Введите пароль: ')
pas = 'python123'
while passw != pas and hp > 0:
    hp -= 1
    if hp > 0:
        print('Пароль не верный введите еще раз')
        passw = input('Введите пароль: ')
    else:
        print('Вы ввели пароль не правильно 3 раза, вы заблокированны.')
        break
if passw == pas:
    print('Вход разрешен')
else:
    print('Вход запрещен')
