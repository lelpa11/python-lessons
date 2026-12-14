age = int(input('Возраст: '))
zp = int(input('Зарплата: '))
debt = int(input('Есть долги ? (1 - да 0 - нет)'))
if age >= 18 and zp >= 1000 and debt == 0:
     print (f'Одобрено! Выдаем без вопросов.')
elif age >= 18 and zp >= 500:
     print (f'Одобрим с получителем.')
else:
     print ('Отказ.')

x = int('5')