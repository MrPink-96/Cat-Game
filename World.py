from Information import info
from randomAnimal import *
from Places import *
from staff import *
from Animals import *
import random
import os


class World():
    def __init__(self):
        self.__info = info()
        print("Сколько людей будет в игре изначально: ")
        count_Human = int(input("> "))
        while not (count_Human > 0 and self.__info.get_name_human(True) >= count_Human):
            count_Human = int(
                input(f"Введите корректное число, больше 0 и меньше {self.__info.get_name_human(True)}: "))
        for i in range(count_Human):
            hum = Human(*creating_animal('human', self.__info))
            self.__info.add_human(hum)
        print("Сколько кошек будет в игре изначально: ")
        count_cat = int(input("> ")) + count_Human
        for i in range(count_cat):
            larva_cat = Yard_cat(*creating_animal('cat', self.__info))
            self.__info.add_animal(larva_cat)

        for i in self.__info.get_human().values():
            id = random.randint(0, len(self.__info.get_animal()) - 1)

            cat = self.__info.get_animal()[id]
            i.tame(cat, self.__info)

    def inf(self):
        return self.__info

    def kick_out(self):
        os.system("cls")
        cats = self.__info.get_player().get_pet()
        if len(cats) == 0:
            print("У вас нет котов.")
            return True
        print("Выберите номер кота.")
        for i in range(len(cats)):
            print(f"{i} - {cats[i].get_name()}")
        n = int(input("\n> "))
        while not (n < len(cats) and n >= 0):
            print("\n--Некорректно указан номер--\n")
            n = int(input("Укажите корректно номер: "))
        self.__info.get_player().abandon_cat(cats[n], self.__info)
        print("Мяу, злой человек!")

    def discription(self, change=False, eat=False):
        os.system("cls")
        cats = self.__info.get_player().get_pet()
        if len(cats) == 0:
            print("У вас нет котов.")
            return True
        if change:
            print("Выберите номер кота.")
        else:
            print("Выберите номер кота для просмотра характеристик.")
        for i in range(len(cats)):
            print(f"{i} - {cats[i].get_name()}")
        n = int(input("\n> "))
        while not (n < len(cats) and n >= 0):
            print("\n--Некорректно указан номер--\n")
            n = int(input("Укажите корректно номер: "))
        if change and not eat:
            what = input("'Одежда' или 'Оружие'\n> ")
            while what.lower() != 'одежда' and what.lower() != 'оружие':
                what = input("Укажите корректно'\n> ")
            if what.lower() == 'одежда':
                cats[n].change_clothes()
            if what.lower() == 'оружие':
                cats[n].change_guns()
        elif change and eat:
            cats[n].get_owner().to_eat(cats[n])
        else:
            cats[n].cat_specifications()

    def Goto(self):
        os.system("cls")
        location = input("Выберите вариант куда пойти:\n-Выставка\n-Арена\n-Магазин\n> ")
        if location.lower() == 'арена':
            arenaPlace = Arena(self.__info.get_player(), self.__info.get_human())
            arenaPlace.fight(self.__info)
        elif location.lower() == 'выставка':
            showPlace = Show(self.__info.get_player(), self.__info.get_human())
            showPlace.showNow()
        elif location.lower() == 'магазин':
            shopPlace = Shop(self.__info.get_player(), self.__info)
            shopPlace.buy()
        else:
            print("Данная локация не определена, повторите попытку снова.")

    def creat_player(self):
        os.system("cls")
        name = input("Введите имя своего персонажа: ")
        sex = input("Введите пол своего персонажа(m - man или w - girl): ")
        if sex == 'м':
            sex = 'm'
        elif sex == 'ж':
            sex = 'w'
        while sex != 'm' and sex != 'w':
            sex = input("Введите пол своего персонажа(m - man или w - girl): ")
        pl = Human(*creat_human(self.__info, False, name, sex))
        self.__info.add_player(pl)
        return pl

    def take_cat(self):
        os.system("cls")
        cats = self.__info.get_animal()
        print("Коты и кошки, которых можно приютить: \n")
        if len(cats) == 0:
            print(
                "Вы не можете взять кошку из не откуда. Кошка не сможет появится, если не было кошек. \n--Начните игру заново.--")
            return False
        for i in range(len(cats)):
            cot = cats[i]
            print(
                f"Номер - {i} - Цвет: {cot.get_color()}, голос: {cot.get_voice()}, пол: {cot.get_sex()}, возраст: {cot.get_age()}")
        n = int(input("\nВыберите животное, укажите его номер: "))
        while not (n < len(cats) and n >= 0):
            print("\n--Некорректно указан номер--\n")
            n = int(input("Выберите животное, укажите его номер: "))
        nick = input("Дайте имя кошке: ")
        self.__info.get_player().tame(cats[n], self.__info, nick)

    def breeding_cats(self):
        os.system("cls")
        option = input("Укажите номер варианта:\n1 Свой-Свой\n2 Свой-Чужой\n3 Чужой-Чужой\n> ")
        if option == '1':
            cats_h = self.__info.get_player().get_pet()
            if len(cats_h) >= 2:
                for i in range(len(cats_h)):
                    print(f"{i} - {cats_h[i].get_name()}, {cats_h[i].get_sex()}")
                print("Укажите через пробел два номера.")
                one, two = list(map(int, input('> ').split()))
                cats_h[one].mating(cats_h[two], self.__info)
            else:
                print("Упс, но вы не нашли достаточно котов, чтобы попытаться их сести.")
        elif option == '2':
            cats_h = self.__info.get_player().get_pet()
            cats_y = self.__info.get_animal()
            if len(cats_h) >= 1 and len(cats_y) >= 1:
                print("Ваши коты:")
                for i in range(len(cats_h)):
                    print(f"{i} - {cats_h[i].get_name()}, {cats_h[i].get_sex()}")
                print("\nУличные коты:")
                for i in range(len(cats_y)):
                    print(f"{i} - {cats_y[i].get_color()}, {cats_y[i].get_sex()}")
                print("Укажите через пробел сначала номер своего кота, затем уличного.")
                one, two = list(map(int, input('> ').split()))
                cats_h[one].mating(cats_y[two], self.__info)
            else:
                print("Упс, но вы не нашли достаточно котов, чтобы попытаться их сести.")
        elif option == '3':
            cats_y = self.__info.get_animal()
            if len(cats_y) >= 2:
                for i in range(len(cats_y)):
                    print(f"{i} - {cats_y[i].get_color()}, {cats_y[i].get_sex()}")
                print("Укажите через пробел два номера.")
                one, two = list(map(int, input('> ').split()))
                cats_y[one].mating(cats_y[two], self.__info)
            else:
                print("Упс, но вы не нашли достаточно котов, чтобы попытаться их сести.")
        else:
            print("Такое варианта нет")
