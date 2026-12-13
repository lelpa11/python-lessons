player = {
    'nick': 'lelpa11',
    'lvl': 1,
    'gold': 100
}
earned = int(input('Сколько золота заработал ? '))
player['gold'] = player['gold'] + earned
player['lvl'] = player['lvl'] + 1
print(f'Игрок {player['nick']}: уровень {player['lvl']}, золото {player['gold']}')