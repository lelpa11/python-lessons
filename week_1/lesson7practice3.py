secret = 7
qus = int(input('Введите число: '))
while qus != 7:
    print('Неправильно, попробуйте еще раз')
    qus = int(input('Введите число: '))
if qus == secret:
    print('Верно.')
