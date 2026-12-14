def calc_damage(damage, armor=0):
    final_damage = damage - armor
    if final_damage < 0:
        final_damage = 0
    return final_damage
print(calc_damage(50))
print(calc_damage(armor=20, damage=50))
