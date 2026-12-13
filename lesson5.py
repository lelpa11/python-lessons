cars = ['Audi', 'BMW', 'Mersedes']
new_car = input('Введи марку машины: ')
cars.append(new_car)

print(f'Всего машин: {len(cars)}')

for item in cars:
    print(item)