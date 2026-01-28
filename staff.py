class Ability:
    def __init__(self, name, level, damage):
        self.__name, self.__level, self.__damage = name, level, damage

    def hit(self):
        return self.__name, self.__level, self.__damage

    def get_name(self):
        return self.__name

    def get_level(self):
        return self.__level

    def get_damage(self):
        return self.__damage

    def abil_specifications(self, n=0):
        if type(self) == HERACK:
            print(f"{n} - {self.get_name()}:\nУровень - {self.get_level()}\nУрон - {self.get_damage()}\n"
                  f"Оглушение(вероятность нанести дополнительный урон) - +{self.get_stun()}% к урону\n"
                  f"Вероятность оглушения - {self.get_probability()}%\n")
        if type(self) == Fireball:
            print(f"{n} - {self.get_name()}:\nУровень - {self.get_level()}\nУрон - {self.get_damage()}\n"
                  f"Время горения противника - {self.get_time()}с.\nВероятность поджога - {self.get_probability()}%\n")
        if type(self) == Ability:
            print(f"{n} - {self.get_name()}:\nУровень - {self.get_level()}\nУрон - {self.get_damage()}\n")


class Fireball(Ability):
    def __init__(self, level, damage, time, name='Fireball', probability=1):
        super().__init__(name, level, damage)
        self.__time = time
        self.__probability = probability

    def get_probability(self):
        return self.__probability

    def get_time(self):
        return self.__time


class HERACK(Ability):
    def __init__(self, level, damage, stun, name='HERACK', probability=1):
        super().__init__(name, level, damage)
        self.__stun = stun
        self.__probability = probability

    def get_probability(self):
        return self.__probability

    def get_stun(self):
        return self.__stun


class Rig:
    def __init__(self, name, level):
        self.__name, self.__level = name, level

    def get_name(self):
        return self.__name

    def get_level(self):
        return self.__level


class Toy(Rig):
    def __init__(self, name, level, damage, critical_damage):
        super().__init__(name, level)
        self.__damage, self.__critical_damage = damage, critical_damage

    def get_damage(self):
        return self.__damage

    def get_critical(self):
        return self.__critical_damage

    def gun_specifications(self, n='', transition=1):
        print(f"{n} - {self.get_name()}:\nУровень - {self.get_level()}\nУрон - {self.get_damage()}\n"
              f"Вероятность критического урона - {self.get_critical()}%" + "\n" * transition)


class Suit(Rig):
    def __init__(self, name, level, armor, save):
        super().__init__(name, level)
        self.__armor, self.__save = armor, save  # save - защита от способности, горения, оглушения в 100 % измеряется

    def get_armor(self):
        return self.__armor

    def get_save(self):
        return self.__save

    def suit_specifications(self, n='', transition=1):
        print(f"{n} - {self.get_name()}:\nУровень - {self.get_level()}\nЗащита - {self.get_armor()}\n"
              f"Вероятность защиты от способности - {self.get_save()}%" + "\n" * transition)
