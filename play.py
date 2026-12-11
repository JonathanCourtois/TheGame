# -*- coding: utf-8 -*-
import argparse
import os
import random

from src.Object.character import Character
from src.Object.monster import Monster
from src.utils.merchant import Merchant
import src.utils.random_generator as randgen
import src.utils.fight as fight
import src.utils.display as dsp

version = "v0.2"
difficulty = 0

def main(debug=False):

    # Initialize the game
    print(f"\n### Welcome to The Game! | {version} | ###\n\n")
    dsp.dprint(" DEV MSG TO DEV : ADD Utils/message.py where there will be all the messages to display.\n")

    character = Character().manage_save()
    if character is None:
        character = Character().generate()

        os.system('cls' if os.name == 'nt' else 'clear')
        print(f"\nNew character created:\n")

    # Display character stats
    print(character.display_sheet())

    # Start the game loop
    while True:
        action = input("\nWhat would you like to do? (s: stats, i: inventory, e: explore, r: rest, rename: rename character, exit: exit)\n").lower()
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f"### THE GAME | {version} | ###\n")

        if action == 'exit':
            character.save()
            print("\n### Exiting the game. Goodbye! ###")
            break

        elif action == 'rename':
            new_name = input("Enter a new name for your character: ")
            character.name = new_name
            print(f"Character renamed to {character.displayed_name()}!")

        elif action == 's':
            print(f"\nCharacter Stats:\n{character.display_sheet()}")

        elif action == 'i':
            character.manage_inventory()

        elif action == 'r':
            rest_heal = randgen.get_heal(max_heal=3)-1
            character.heal(rest_heal)
            print(f"You rested and recovered {dsp.ctxt(f'{rest_heal}', dsp.Colors.GREEN)} health!")

        elif action == 'e':
            encounter_seed = random.random() # Random seed for encounters

            if encounter_seed < 0.05: # Fight, monster scaled on the character CR
                print("You found a random monster!")
                monster = Monster().generate_ranged(character, cr_range=difficulty)
                print(f"{monster.display_sheet()}")
                if fight.fight([character, monster]) == "dead":
                    return

            elif encounter_seed < 0.2:
                gold = randgen.rand_gold(max_gold=8+int(character.level*2))
                print(f"You found {dsp.ctxt(f'{gold}',dsp.Colors.YELLOW)} gold!")
                character.gold += gold

            elif encounter_seed < 0.4:
                character = encounter_healing_plant(character)

            elif encounter_seed < 0.6:
                print("You found nothing in this peaceful world.")

            elif encounter_seed < 0.8:
                character = encounter_merchant(character)

            else:
                if encounter_monster(character) is None:
                    return

        elif debug: # DEBUG commands, only available with --debug
            if action == 'monster':
                monster = Monster().generate_ranged(character, cr_range=difficulty)
                print(monster.display_sheet(equipment=True, inventory=True, xp=True))

            elif action == 'level':
                level = dsp.ask_int("Enter the level you want to reach: ", 1)
                character.level = level
                print(f"Character leveled up to {level}!")

            elif action == 'motherload':
                gold = dsp.ask_int("Enter the amount of gold you want to add: ", 1)
                character.gold += gold
                print(f"Added {gold} gold to character!")

            elif action == 'xp':
                print(f"\nCharacter Stats:\n{character.display_sheet()}")
                xp = dsp.ask_int("Enter the amount of xp you want to add: ", 1)
                character.xp += xp
                print(f"Added {xp} xp to character!")
                character.Check_level(randomize=False, debug=False)

            elif action == 'fight':
                if encounter_monster(character) is None:
                    return

            elif action == 'merchant':
                character = encounter_merchant(character)

            elif action == 'plant':
                character = encounter_healing_plant(character)

            elif action == 'spawn item':
                item = randgen.generate_item()
                character.add_to_inventory(item)

            elif action in ('spn eqpt', 'eq'):
                equipmt = randgen.generate_equipment()
                character.add_to_inventory(equipmt)

            elif action == 'rg':
                character = Character().generate()
                print(f"New Character Stats:\n{character.display_sheet()}")

            else:
                print("Action not recognized. Please try again.")

        else:
            print("Action not recognized. Please try again.")

def encounter_merchant(character):
    print("You found a merchant!")
    merchant = Merchant().generate(character)
    merchant.trade(character)
    return character

def encounter_healing_plant(character):
    print("You found a healing plant!\n")
    some_life = randgen.get_heal()
    character.heal(some_life)
    return character

def encounter_monster(character):
    print("You encountered a monster!")
    monster = Monster().generate_ranged(character, cr_range=difficulty)
    if fight.fight([character, monster]) == "dead":
        return None
    return character

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="The Game - a console roguelike")
    parser.add_argument("--debug", action="store_true", help="enable debug commands in the game loop")
    args = parser.parse_args()
    main(debug=args.debug)
