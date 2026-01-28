from Animals import *
from parameters import *
import random
from staff import *
from randomAnimal import *
import time
import os


class Place():
    def __init__(self, player, human):
        self.__player, self.__human = player, human

    def get_human(self):
        return self.__human

    def get_player(self):
        return self.__player


class Arena(Place):
    def __init__(self, player, human):
        super().__init__(player, human)

    def fight(self, info):
        os.system("cls")
        if len(list(self.get_human())) == 0:
            print("Увы, никого не осталось, кто хотел бы сразиться. Без противников бой не состоится.\n")
            return True
        if len(self.get_player().get_pet()) == 0:
            print("Увы, но участвовать без котов нельзя.\n")
            return True
        enemy = self.choosing_opponent()
        opponent = enemy.get_pet()[0]
        # self.to_eat(opponent, False)
        self.get_player().to_eat(opponent, False)
        our = self.our_cat()
        if self.casual_sex(our, opponent, info):
            return True
        else:
            os.system("cls")
            print(f"Бой между {our.get_name()} и {opponent.get_name()} начинается!")
            who = random.choice([our, opponent])
            print(f"Первый удар наносит {who.get_name()}.")
            win = self.visual_combat(our, opponent)
            if win == False:
                while our.get_health() > 0 and opponent.get_health() > 0:
                    if who == our:
                        who = opponent
                        what = self.choosing_attack(our)
                        # self.to_eat(our)
                        self.get_player().to_eat(our)
                        self.hit(our, what, opponent)
                    else:
                        who = our
                        what = self.choosing_attack(opponent, False)
                        self.hit(opponent, what, our)
                if our.get_health() > 0:
                    win = our
                elif opponent.get_health() > 0:
                    win = opponent
            if win == our:
                lose = opponent
            else:
                lose = our
            self.Awarding(win, lose, enemy, info)

    def Awarding(self, win, lose, enemy, info):
        print(f"\n\n-Поздравляем победителя - {win.get_name()} и его хозяина {win.get_owner().get_name()}.\n")
        print(f"В награду победителю достается приз - 1000 монет, а также повышение уровня на 6 ед.\n")
        print(f"Проигравший кот {lose.get_name()} так растроился, что больше не захотел существовать.")
        if lose.get_owner() == self.get_player():
            print(f"Вам, {self.get_player().get_name()}, необходимо найти другого кота для прохождения игры.")
            win.change_level(6)
            self.get_player().del_cat(lose)
        elif enemy == lose.get_owner():
            win.change_level(6)
            self.get_player().change_money(1000)
            info.del_human(enemy.get_name())
        else:
            print("\n\n-----Ошибка награждения-----\n\n")
        print()

    def hit(self, player1, what, player2):
        suit = player2.get_rigs()[1][0]
        armor = [suit.get_level(), suit.get_armor(), suit.get_save()]
        damage = what.get_damage() + what.get_level()
        if type(what) == Toy:
            if what.get_critical() >= random.randint(0, 100):
                damage = damage * 3
            hp = int((damage / (armor[1] + armor[0])) * 100)
            if player2.get_health() - hp <= 0:
                print(f"{player1.get_name()} нанес сокрущающий удар {player2.get_name()}!")
                print(f"{player2.get_name()} - ААААЙ, я маслину словил!")
                player2.change_health(-100)
            else:
                print(f"{player1.get_name()} уменьшил здоровье {player2.get_name()} на {hp}.")
                player2.change_health(-hp)


        elif type(what) == Ability:
            if armor[2] > random.randint(0, 100):
                print(f"Урон от способности {player1.get_name()} был снижен до 90%, благодаря характеристики брони.")
                damage = int(damage * 0.1 + 1)
            hp = int((damage / (armor[1] + armor[0])) * 100)
            if player2.get_health() - hp <= 0:
                print(f"{player1.get_name()} нанес сокрущающий удар {player2.get_name()}!")
                print(f"{player2.get_name()} - ААААЙ, я маслину словил!")
                player2.change_health(-100)
            else:
                print(f"{player1.get_name()} уменьшил здоровье {player2.get_name()} на {hp}.")
                player2.change_health(-hp)

        elif type(what) == Fireball:
            if what.get_probability() > random.randint(0, 100):
                damage = damage + damage * what.get_time()
                print(f"{player1.get_name()} смог поджечь противника")
            if armor[2] > random.randint(0, 100):
                print(f"Урон от способности {player1.get_name()} был снижен до 90%, благодаря характеристики брони.")
                damage = int(damage * 0.1 + 1)
            hp = int((damage / (armor[1] + armor[0])) * 100)
            if player2.get_health() - hp <= 0:
                print(f"{player1.get_name()} нанес сокрущающий удар {player2.get_name()}!")
                print(f"{player2.get_name()} - ААААЙ, я маслину словил!")
                player2.change_health(-100)
            else:
                print(f"{player1.get_name()} уменьшил здоровье {player2.get_name()} на {hp}.")
                player2.change_health(-hp)

        elif type(what) == HERACK:
            if what.get_probability() > random.randint(0, 100):
                print(f"{player1.get_name()} смог оглушить противника, для на несения второго удара.")
                damage = int((1 + what.get_stun() / 100) * damage)

            if armor[2] > random.randint(0, 100):
                print(f"Урон от способности {player1.get_name()} был снижен до 90%, благодаря характеристики брони.")
                damage = int(damage * 0.1 + 1)
            hp = int((damage / (armor[1] + armor[0])) * 100)
            if player2.get_health() - hp <= 0:
                print(f"{player1.get_name()} нанес сокрущающий удар {player2.get_name()}!")
                print(f"{player2.get_name()} - ААААЙ, я маслину словил!")
                player2.change_health(-100)
            else:
                print(f"{player1.get_name()} уменьшил здоровье {player2.get_name()} на {hp}.")
                player2.change_health(-hp)
        else:
            print("---Ошибка Оружие не использовалось---")

    def visual_combat(self, our, opponent):
        if our.get_level() >= 2 * opponent.get_level() and random.randint(0, 100) > 60 or \
                opponent.get_level() >= 2 * our.get_level() and random.randint(0, 100) > 60:
            if our.get_level() >= 2 * opponent.get_level():
                print(f"Бой завершился моментально {our.get_name()}"
                      f" победил одним взглядом {opponent.get_name()}, противник бежал.")
                return our
            else:
                print(f"Бой завершился моментально {opponent.get_name()}"
                      f" победил одним взглядом {our.get_name()}, он решил не нападать на столько крутого противника.")
                return opponent
        return False

    def choosing_attack(self, cat, play=True):
        if play:
            action = input("\nЧто вы хотите использовать?\n-Способность\n-Оружие\n> ")
        else:
            action = random.choice(['Способность', 'Оружие'])
        while action.lower() != 'способность' and action.lower() != 'оружие':
            action = input("Укажите корректно\n> ")
        if action.lower() == 'способность':
            if play:
                print("\nНавыбор:")
                cat.cat_abil()
                action = input("Укажите название: ")
                while not action in cat.get_abilities():
                    action = input("Укажите корректное название: ")
            else:
                action = random.choice(list(cat.get_abilities()))
            return cat.get_abilities()[action]

        elif action.lower() == 'оружие':
            if play:
                print("\nНавыбор:")
                cat.cat_gun()
                action = int(input("Укажите номер: "))
                while not (len(cat.get_rigs()[0]) > action and action >= 0):
                    action = int(input("Укажите корректный номер: "))
            else:
                action = random.randint(0, len(cat.get_rigs()[0]) - 1)
            return cat.get_rigs()[0][action]

    def casual_sex(self, our, opponent, info):
        if opponent.get_sex() != our.get_sex() and random.randint(0, 100) < 25:
            print(
                f"Увы, но {our.get_name()} и {opponent.get_name()} решили отказаться от соревнования, предавшись плотским утехам.")
            our.mating(opponent, info)
            return True

    def our_cat(self):
        os.system("cls")
        print("Выберите своего бойца:")
        cats = self.get_player().get_pet()
        for i in range(len(cats)):
            print(f"{i} - {cats[i].get_name()}")
        our = int(input("> "))
        while not (our >= 0 and our < len(cats)):
            our = input("Укажите корректный номер: ")
        return cats[our]

    def choosing_opponent(self):
        decision = input("Вы хотите для сражения выбрать определенного противника?\n> ")
        while (decision.lower() not in ['да', 'yes', 'конечно', 'угу', '+']) and (
                decision.lower() not in ['no', 'нет', 'не', '-']):
            decision = input("Дайте четкий ответ")
        if decision.lower() in ['да', 'yes', 'конечно', 'угу', '+']:
            print("Возможные противники:")
            opp = self.get_human()
            for op in opp:
                print(f"{opp[op].get_name()}, уровень - {opp[op].get_level()}")
            op = input("Кого вызываете на дуэль?\n> ")
            while op not in opp:
                op = input("Укажите существующего противника\n> ")
            return opp[op]
        elif decision.lower() in ['no', 'нет', 'не', '-']:
            human = random.choice(list(self.get_human()))
            return self.get_human()[human]


class Show(Place):
    def __init__(self, player, human):
        super().__init__(player, human)

    def showNow(self):
        os.system("cls")
        if len(list(self.get_human())) == 0:
            print("Увы, никого не осталось, кто хотел бы показать своего кота на выставке."
                  " Без противников выставка не состоится.\n")
            return True
        if len(self.get_player().get_pet()) == 0:
            print("Увы, но участвовать без котов нельзя.\n")
            return True
        cats = self.catsExhibition()
        rating = {}
        print("В выставке участвуют:")
        for c in cats:
            print(f"{c.get_name()} - Хозяин: {c.get_owner().get_name()}")
            balls = 0
            hel = c.get_health()
            age = c.get_age()
            lev = c.get_level()
            balls += hel + lev + abs(30 - age)
            rating[balls] = c
        threeWin, k = list(sorted(rating, reverse=True))[:2], 2
        if len(rating) > 2:
            threeWin += [random.choice(sorted(rating, reverse=True)[2:])]
            k = 3
        print("\nПретенденты:")
        for i in threeWin:
            print(f"-{rating[i].get_name()}")
        time.sleep(3)
        n = 1
        print("\nИтоги:")
        for i in random.sample(threeWin, k):
            print(f"{n} - место: {rating[i].get_name()}, ур +{3 - n}, деньги +{500 - int((n != 1) * 100 * (n + 0.5))}")
            self.accrual_prizes(rating[i], 3 - n, 500 - int((n != 1) * 100 * (n + 0.5)))
            n += 1

    def accrual_prizes(self, who, level, money):
        who.get_owner().change_money(money)
        who.change_level(level)
        who.get_owner().change_level(level)

    def catsExhibition(self):
        other_cats = [*self.get_player().get_pet()]
        humans = self.get_human()
        for h in humans:
            other_cats.append(*humans[h].get_pet())
        return other_cats


class Shop(Place):
    def __init__(self, player, info, human=[]):
        super().__init__(player, human)
        self.__toys = []
        self.__dress = []
        for i in range(5):
            g = gun(random.randint(3, 30), info)
            money = random.randint(g.get_damage() * 4, g.get_damage() * 6)
            #money = random.randint(g.get_damage() * 20, g.get_damage() * 30) Слишком большие цены выходили
            self.__toys.append([g, money])
            d = dress(random.randint(3, 30), info)
            money = random.randint(d.get_armor() * 4, d.get_armor() * 6)
            #money = random.randint(d.get_armor() * 20, d.get_armor() * 30) Слишком большие цены выходили
            self.__dress.append([d, money])

    def buy(self):
        os.system("cls")
        print(f"Ваши сбережения: {self.get_player().get_money()}")
        what = input(
            "Укажите какой раздел магазина посетить:\nЕда\nОдежда\nОружие\nИли 'Выйти' из магазина\n> ").lower()
        while not (what == 'выйти' or what == 'еда' or what == 'одежда' or what == 'оружие'):
            what = input('Укажите корректный раздел магазина\n> ')
        if what == 'выйти':
            return True
        print("\nВы можете купить: ")
        if what == 'еда':
            self.eat()
        elif what == 'оружие':
            self.gun()
        elif what == 'одежда':
            self.dress()

    def dress(self):
        while len(self.__dress) != 0:
            os.system("cls")
            for i in range(len(self.__dress)):
                d = self.__dress[i]
                d[0].suit_specifications(i, 0)
                print(f"--Стоимость - {d[1]}\n")
            print(f"\nУ вас: {self.get_player().get_money()} монет.")
            what = input('Что берете?\n>')
            if what.lower() == 'выйти':
                return True
            what = int(what)
            if what >= 0 and what < len(self.__dress):
                mon = self.__dress[what][1]
                if mon <= self.get_player().get_money():
                    self.get_player().change_money(-mon)
                    self.get_player().add_dress(self.__dress.pop(what)[0])
                else:
                    print('У вас недостаточно средств.')
            else:
                print('Такого товара не существует.')

        print("Товар закончился в магазине, приходите позже.\nСпасибо за покупки!")

    def gun(self):
        while len(self.__toys) != 0:
            os.system("cls")
            for i in range(len(self.__toys)):
                g = self.__toys[i]
                g[0].gun_specifications(i, 0)
                print(f"--Стоимость - {g[1]}\n")
            print(f"\nУ вас: {self.get_player().get_money()} монет")
            what = input('Что берете?\n>')
            if what.lower() == 'выйти':
                return True
            what = int(what)
            if what >= 0 and what < len(self.__toys):
                mon = self.__toys[what][1]
                if mon <= self.get_player().get_money():
                    self.get_player().change_money(-mon)
                    self.get_player().add_gun(self.__toys.pop(what)[0])
                else:
                    print('У вас недостаточно средств.')
            else:
                print('Такого товара не существует.')
        print("Товар закончился в магазине, приходите позже.\nСпасибо за покупки!")

    def eat(self):
        et = {'Элексир жизни': [100, 450], 'Сыр': [50, 250], 'Пиво': [25, 150], 'Квас': [40, 200]}
        for e in et:
            print(f"-{e}, повышает здоровье на {et[e][0]}, стоимость {et[e][1]}.")
        print("\nУкажите название товара или 'Выйти'")
        what = input('>')
        while what.lower() != 'выйти':
            if what in et:
                mon = et[what][1]
                if mon <= self.get_player().get_money():
                    self.get_player().change_money(-mon)
                    self.get_player().add_eat(what, et[what][0])
                    print(f"У вас осталось: {self.get_player().get_money()}")
                else:
                    print('У вас недостаточно средств.')
            else:
                print('Такого товара не существует.')
            what = input('Что-то еще?\n>')
