price = int(input('Сколько стоит цель в долларах ? '))
mountly = int(input('Сколько ты готов откладывать каждый месяц ? '))
months = price / mountly
print (f'Тебе понадобится {months} месяцев ')