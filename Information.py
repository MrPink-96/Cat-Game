from parameters import *
import random
from text import *


class info:
    def __init__(self):
        self.__set_name_human = lots_of_name_human()
        self.__set_name_abil = lots_of_name_abil()
        self.__set_abil_cat = lots_of_abil_cat()
        self.__set_voice = lots_of_voice()
        self.__set_colors = lots_of_colors()
        self.__set_nick_cat = nick_cat()
        self.__set_fair = lots_of_fair()
        self.__set_herack = lots_of_HER()
        self.__set_toy = lots_of_toy()
        self.__set_suit = lots_of_suit()
        self.__set_human = {}
        self.__set_animal = []
        self.__player = None

    def add_player(self, who):
        self.__player = who

    def get_player(self):
        return self.__player

    def get_toy(self):
        return self.__set_toy

    def get_suit(self):
        return self.__set_suit

    def get_her(self):
        return self.__set_herack

    def get_fair(self):
        return self.__set_fair

    def get_nick_cat(self):
        return self.__set_nick_cat

    def get_name_human(self, lenght=False):
        if lenght:
            return len(list(self.__set_name_human))
        name = random.choice(self.__set_name_human)
        del self.__set_name_human[self.__set_name_human.index(name)]
        return name

    def check_name_human(self, name):
        if name in self.__set_name_human:
            del self.__set_name_human[self.__set_name_human.index(name)]

    def get_abil_cat(self):
        return self.__set_abil_cat

    def get_name_abil(self):
        return self.__set_name_abil

    def get_colors(self):
        return self.__set_colors

    def get_voices(self):
        return self.__set_voice

    def get_human(self):
        return self.__set_human

    def get_animal(self):
        return self.__set_animal

    def del_animal(self, who):  # удаляем по индексу, вводится индекс
        del self.__set_animal[who]

    def del_human(self, who):
        del self.__set_human[who]
        self.__set_name_human.append(who)

    def add_human(self, hum):
        self.__set_human[hum.get_name()] = hum

    def add_animal(self, anim):
        self.__set_animal.append(anim)
