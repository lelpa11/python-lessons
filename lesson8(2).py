def get_cheap_items(prices_list):
    cheap = []
    for get in prices_list:
        if get < 500:
            cheap.append(get)
    return cheap
all_prices = [1200, 300, 450, 800, 1500]
print(get_cheap_items(all_prices))