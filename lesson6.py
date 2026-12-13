orders = [400, 1500, 900, 3200, 1000]
for o in orders:
    if o >= 1000:
        print(f'Крупная сумма: {o}')
del_sum = int(input('Какую сумму удалить ?'))
if del_sum in orders:
    orders.remove(del_sum)
    print(orders)
else:
    print('Такой суммы в списке нет.')
