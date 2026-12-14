def get_price(price, discount=0):
    final_price = price - discount
    if final_price < 0:
        final_price = 0
    return final_price
print(get_price(1000))
print(get_price(discount=200, price=1000))
print(get_price(500, 700))
