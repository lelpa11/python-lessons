age = int(input('Сколько тебе лет? '))
if age < 0 or age > 120:
    print('Некорректный возраст. ')
elif age >= 18 and age <= 60:
    print('Доступ разрешен. ')
else:
    print('Доступ запрещен. ')