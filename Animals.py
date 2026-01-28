from Information import info
from staff import *

from randomAnimal import *
import random
import inspect
import os


class Animals():
    def __init__(self, color, age, sex, health, level, abilities):
        self.__color, self.__age, self.__sex, self.__health, self.__abilities, self.__level = color, age, sex, health, abilities, level

    def get_level(self):
        return self.__level

    def change_level(self, x):
        self.__level = self.__level + x

    def get_abilities(self):
        return self.__abilities

    def get_color(self):
        return self.__color

    def birthday(self):
        self.__age += 1

    def get_age(self):
        return self.__age

    def get_health(self):
        return self.__health

    def get_sex(self):
        return self.__sex

    def change_health(self, hp):
        self.__health = self.__health + hp
        if self.__health > 100:
            self.__health = 100
        if self.__health < 0:
            self.__health = 0

    def mating(self, two_animal, info):
        one_animal = self
        print()
        if type(one_animal) in [Yard_cat, Cat] and type(two_animal) in [Yard_cat,Cat] and\
                one_animal.get_sex() != two_animal.get_sex():
            probability = random.randint(0, 100)
            if probability > 65:
                larva_cat = Yard_cat(*creating_animal('cat', info, True))
                print(f"У них родился котенок {larva_cat.get_color()}, {larva_cat.get_voice()}.\n")
                info.add_animal(larva_cat)
            else:
                print("Они не захотели чего-то больше.\n")
        else:
            print("Случка невозможна.\n")


class Yard_cat(Animals):
    def __init__(self, color, age, sex, health, voice, level, abilities, rigs):
        super().__init__(color, age, sex, health, level, abilities)
        self.__voice = voice
        self.__rigs = rigs

    def change_suit(self, what):
        self.__rigs[1][0] = what

    def add_toy(self, what):
        self.__rigs[0].append(what)

    def get_rigs(self):
        return self.__rigs

    def get_voice(self):
        return self.__voice

    def home_animal(self, owner, nick, info):
        info.del_animal(info.get_animal().index(self))
        if nick == 'No name':
            nick = random.choice(info.get_nick_cat())
            self = Cat(self.get_color(), self.get_age(), self.get_sex(), self.get_health(), self.get_voice(),
                       nick, owner, self.get_level(), self.get_abilities(), self.get_rigs())
        else:
            self = Cat(self.get_color(), self.get_age(), self.get_sex(), self.get_health(), self.get_voice(),
                       nick, owner, self.get_level(), self.get_abilities(), self.get_rigs())
        return self


class Cat(Yard_cat):
    def __init__(self, color, age, sex, health, voice, name, owner, level, abilities,
                 rigs):
        super().__init__(color, age, sex, health, voice, level, abilities, rigs)
        self.__name = name
        self.__owner = owner

    def get_name(self):
        return self.__name

    def get_owner(self):
        return self.__owner

    def street_cat(self, info):
        self = Yard_cat(self.get_color(), self.get_age(), self.get_sex(), self.get_health(), self.get_voice(),
                        self.get_level(), self.get_abilities(), self.get_rigs())
        info.add_animal(self)
        return self

    def cat_specifications(self):
        os.system("cls")
        cat = self
        print("\nХарактеристики кошки:\n")
        print(
            f"1 - Имя: {cat.get_name()}\n2 - Цвет: {cat.get_color()}\n3 - Возраст: {cat.get_age()}"
            f"\n4 - Уровень: {cat.get_level()}\n5 - Здоровье: {cat.get_health()}\n6 - Пол: {cat.get_sex()}"
            f"\n7 - Голос: {cat.get_voice()}\n8 - Хозяин: {cat.get_owner().get_name()}")
        print("\nВозможности:\n")
        print("Способность:\n")
        self.cat_abil()
        print("Оружие:\n")
        self.cat_gun()
        print("Одежда:\n")
        self.cat_suit()

    def cat_abil(self):
        ab = self.get_abilities()
        key = list(ab)
        for i in range(len(key)):
            ab[key[i]].abil_specifications(i)

    def cat_gun(self):
        gun = self.get_rigs()[0]
        for i in range(len(gun)):
            gun[i].gun_specifications(i)

    def cat_suit(self):
        suit = self.get_rigs()[1]
        for i in range(len(suit)):
            suit[i].suit_specifications(i)

    def change_guns(self):
        os.system("cls")
        print("Укажите что сделать с оружием - 'Добавить'" + "или 'Забрать', но одно должно остаться."
              * (len(self.get_rigs()[0]) > 1))
        print("Чтобы закрыть инвентарь - 'Выйти'")
        do = input('> ').lower()
        if do == 'забрать':
            while len(self.get_rigs()[0]) != 1:
                os.system("cls")
                print("В данный момент у кота есть: ")
                for i in range(len(self.get_rigs()[0])):
                    n = self.get_rigs()[0][i]
                    n.gun_specifications(i)
                what = input("Укажите номер или 'Выйти'\n> ").lower()
                if what == 'выйти':
                    return True
                n = int(what)
                while not (n < len(self.get_rigs()[0]) and n >= 0):
                    n = int(input("Укажите корректный номер: "))
                self.get_owner().add_gun(self.get_rigs()[0].pop(n))
            print("Осталось одно оружие, его невозможно забрать.")
        if do == 'добавить':
            while len(self.get_owner().get_set()[0]) != 0:
                os.system("cls")
                print("В данный момент у человека имеется: ")
                for i in range(len(self.get_owner().get_set()[0])):
                    n = self.get_owner().get_set()[0][i]
                    n.gun_specifications(i)
                what = input("Укажите номер или 'Выйти'\n> ").lower()
                if what == 'выйти':
                    return True
                n = int(what)
                while not (n < len(self.get_owner().get_set()[0]) and n >= 0):
                    n = int(input("Укажите корректный номер: "))
                now = self.get_owner().get_set()[0].pop(n)
                self.add_toy(now)
            print("У человека больше нет оружия")

    def change_clothes(self):
        os.system("cls")
        now = self.get_rigs()[1][0]
        print("В данный момент на кота надето: ")
        now.suit_specifications()
        if input('Хотите сменить одежду?\n> ').lower() == 'да':
            all = self.get_owner().get_set()[1]
            if len(all) >= 1:
                print("\nДоступно:")
                for i in range(len(all)):
                    all[i].suit_specifications(i)
                n = input("Укажите номер: ").lower()
                if n == 'выйти':
                    return True
                n = int(n)
                while not (n < len(all) and n >= 0):
                    n = int(input("Укажите корректный номер: "))
                self.get_owner().add_dress(now)
                now = self.get_owner().get_set()[1].pop(n)
                self.change_suit(now)
            else:
                print("У вас нет другой одежды.")


class Human(Animals):
    def __init__(self, color, age, sex, health, name, level, abilities, pets, money=100500,
                 eat=None, set=None):
        super().__init__(color, age, sex, health, level, abilities)
        self.__name = name
        self.__pets = pets
        self.__money = money
        if eat == None:
            self.__eat = eat = {'Элексир': [50], 'Булка с маком': [25]}
        if set == None:
            self.__set = [[], []]

    def add_eat(self, nam, et):
        if nam in self.__eat:
            self.__eat[nam].append(et)

        else:
            self.__eat[nam] = [et]

    def get_set(self):
        return self.__set

    def add_gun(self, gun):
        self.__set[0].append(gun)

    def add_dress(self, dress):
        self.__set[1].append(dress)

    def take_eat(self):
        os.system("cls")
        et = [0]
        print("Выберите еду:")
        for e in self.__eat:
            print(f"'{e}' {len(self.__eat[e])}шт. пополнение здоровья на {self.__eat[e][0]}")
        print("Чтобы закрыть рюкзак - Выйти")
        while e.lower() != 'выйти':
            e = input("> ")
            while e not in self.__eat and e.lower() != 'выйти':
                e = input("Укажите существующую еду: ")
            if e.lower() != 'выйти':
                et.append(self.__eat[e].pop())
                if len(self.__eat[e]) == 0:
                    del self.__eat[e]
        return et

    def to_eat(self, cat, play=True):
        os.system("cls")
        if play:
            print(f"Количество здоровья вашего кот - {cat.get_health()}.")
            if len(list(self.__eat)) != 0:
                if input("Хотите накормить своего кота? ").lower() == 'да':
                    et = cat.get_owner().take_eat()
                    for i in et:
                        cat.change_health(i)
                os.system("cls")
                return True
            else:
                print("У вас нет еды.")
                return True
        else:
            cat.change_health(100)
            return True

    def get_money(self):
        return self.__money

    def change_money(self, x):
        self.__money = self.__money + x

    def tame(self, pet, info, nick='No name'):
        pet = pet.home_animal(self, nick, info)
        self.__pets.append(pet)

    def get_random_pet(self):
        pet = random.choice(self.get_pet())
        return pet

    def get_pet(self):
        return self.__pets

    def get_name(self):
        return self.__name

    def abandon_cat(self, cat, info):
        del self.__pets[self.__pets.index(cat)]
        cat = cat.street_cat(info)

    def del_cat(self, cat):
        del self.__pets[self.__pets.index(cat)]
