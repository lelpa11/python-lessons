age = int(input('Напиши свой возраст: '))
if age < 7:
    print('Ты ребенок')
elif age >= 7 and age <= 17:
    print('Ты подросток')
elif age >= 18 and age <= 64:
    print('Ты взрослый')
elif age >= 65:
    print('Ты пенсионер')