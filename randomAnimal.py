import random
from staff import *


def creating_animal(who, inf, birth=False, name=False):
    if who == 'human':
        return creat_human(inf, birth, name)
    elif who == 'cat':
        return creat_cat(inf, birth)


def creat_cat(inf, birth):
    set_abilka = {}
    health = 100
    sex = random.choice(['m', 'w'])

    if birth:
        age = 0
        level = 1
    else:
        age = random.randint(1, 9)
        level = random.randint(age - age // 3, 3 * age)

    color = random.choice(inf.get_colors())
    k = random.randint(1, 3)
    skill = random.choices(['fire', 'her', 'simple'], k=k)
    voice = random.choice(inf.get_voices())

    if 'simple' in skill:
        name = random.choice(inf.get_abil_cat())
        set_abilka[name] = simple(inf, level, name)

    if 'her' in skill:
        name = random.choice(inf.get_her())
        set_abilka[name] = her(inf, level, name)

    if 'fire' in skill:
        name = random.choice(inf.get_fair())
        set_abilka[name] = fire(inf, level, name)

    toy = [gun(level, inf)]
    suit = [dress(level, inf)]
    rigs = [toy, suit]

    return color, age, sex, health, voice, level, set_abilka, rigs


def simple(inf, level, name):
    degree = random.randint(1, level * 2)
    stun = random.randint(level, int(level * 1.5))

    return Ability(name, degree, stun)


def fire(inf, level, name):
    probability = random.randint(level, level * 10) % 100
    degree = random.randint(level, level * 2)
    damage = random.randint(degree, degree * 3)
    time = random.randint(1, 20)

    return Fireball(degree, damage, time, name, probability)


def her(inf, level, name):
    probability = random.randint(level, level * 10) % 100
    degree = random.randint(level, level * 3)
    damage = random.randint(degree * 2, degree * 3)
    stun = random.randint(1, 90)

    return HERACK(degree, damage, stun, name, probability)


def creat_human(inf, birth, name, sex=''):
    health = 100
    set_abilka = {}
    if len(sex) == 0:
        sex = random.choice(['m', 'w'])
    if not name:
        name = inf.get_name_human()
    while name in inf.get_human().keys():
        name = input("Введите другое имя. Имя не может повторятся у людей.\n> ")
    inf.check_name_human(name)

    if birth:
        age = 0
        level = 1
    else:
        age = random.randint(14, 100)
        level = random.randint(age - age // 3, 3 * age)
    color = random.choice(inf.get_colors())

    if random.randint(0, 100) > 90:
        skill = random.choice(inf.get_name_abil())
        set_abilka[skill] = Ability(skill, random.randint(1, level * 2), random.randint(1, level * 2))

    return color, age, sex, health, name, level, set_abilka, []


def dress(level, inf):
    name_dress = random.choice(inf.get_suit())

    if name_dress == 'Куртка с золотым скорпионом':
        level_dress = random.randint(level * 4, level * 10)
        armor = 1000
        save = 100
    else:
        level_dress = random.randint(level, level * 3)
        armor = random.randint(*sorted([level_dress, 500]))
        save = random.randint(1, 80)

    return Suit(name_dress, level_dress, armor, save)


def gun(level, inf):
    name_gun = random.choice(inf.get_toy())

    if name_gun == 'Молоток Райана Гослинга':
        level_gun = random.randint(level * 4, level * 10)
        damage = 500
        critical = 100
    else:
        level_gun = random.randint(level, level * 3)
        damage = random.randint(*sorted([level_gun, 200]))
        critical = random.randint(1, 80)

    return Toy(name_gun, level_gun, damage, critical)
