import random
secret = random.randint (1, 20)
hp = 5
while True:
    try:
        ch = int(input('Скажи число '))
        if secret < ch:
            hp = hp - 1
            print('Загаданное число меньше ')
        elif secret > ch:
            hp = hp - 1
            print('Загаданное число больше')
        else:
            print('Красава, угадал! ')
            break
        if hp == 0:
            print(f'У тебя закончились жизни и ты трагически погиб) загаданное число было {secret}')
            break
    except ValueError:
        print('Ошибка! Тут нужно написать число')