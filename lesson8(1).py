def get_names(names_list):
    good_names = []
    for name in names_list:
        if name != 'Бот':
            good_names.append(name)
    return good_names

users = ['Тима', 'Бот', 'Варя']
na = get_names(users)
print (na)

x = int('5')