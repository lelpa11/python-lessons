market = {'Нож':500, 'Аптечка':100, 'Броня':800}
inventory = []
balance = 1000 
def show_market(items):
    for name, price in items.items():
        print(f'{name} - {price} монет')
def buy_item(items, inv, money):
    choice = input('Что ты хочешь купить ?')
    if choice in items:
        price = items[choice]
        if money >= price:
            money = money - price
            inv.append(choice)
            print(f'Купленно: {choice}')
        else:
            print('Не хватает денег!')
    else:
        print('Такого товара нет.')
    return money
def add_lot(items, name, price=150):
    
