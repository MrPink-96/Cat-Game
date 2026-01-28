import os
from Information import *
from text import *
from Animals import *
from World import *


def Start_Word():
    help_messages()
    command = ''
    print(" *Нажмите 'enter', чтобы начать игру.")
    if len(input('\n> ')) == 0:
        os.system("cls")
    w = World()
    w.creat_player()
    w.take_cat()
    while 'стоп' not in command.lower() or w.inf().get_human()>0:
        try:
            command = input('\nВведите команду\n> ').lower()
            os.system("cls")
            if command == 'помощь':
                help_messages()
            elif command == 'характеристика':
                w.discription()
            elif command == 'экипировка':
                w.discription(True)
            elif command == 'приютить':
                w.take_cat()
            elif command == 'место':
                w.Goto()
            elif command == 'выгнать':
                w.kick_out()
            elif command == 'кормить':
                w.discription(True, True)
            elif command == 'свести':
                w.breeding_cats()
            else:
                print('Команда не определена, введите заново.')
        except Exception as error:
            print(error)
    if w.inf().get_human()==0:
        print("Игра пройдена, вы самый влиятельный в городе!")

try:
    Start_Word()
except Exception as error:
    print(error)
