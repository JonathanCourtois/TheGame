# -*- coding: utf-8 -*-
import argparse
import random

from src.Object.character import Character
from src.Object.monster import Monster
from src.utils.merchant import Merchant
import src.utils.random_generator as randgen
import src.utils.fight as fight
import src.utils.display as dsp
from src.utils.console import console

version = "v0.2"
difficulty = 0

def main(debug=False):

    # Initialize the game
    console.rule(f"[header]Welcome to The Game | {version}[/]")
    dsp.dprint(" DEV MSG TO DEV : ADD Utils/message.py where there will be all the messages to display.\n")

    character = Character().manage_save()
    if character is None:
        character = Character().generate()

        console.clear()
        console.print("[info]\nNew character created:[/]")

    # Display character stats
    console.print(character.display_sheet())

    # Start the game loop
    while True:
        action = console.input("\nWhat would you like to do? (s: stats, i: inventory, e: explore, r: rest, rename: rename character, exit: exit)\n").lower()
        console.clear()
        console.rule(f"[header]THE GAME | {version}[/]")

        if action == 'exit':
            character.save()
            console.print("[header]### Exiting the game. Goodbye! ###[/]")
            break

        elif action == 'rename':
            new_name = console.input("Enter a new name for your character: ")
            character.name = new_name
            console.print(f"Character renamed to {character.displayed_name()}!")

        elif action == 's':
            console.print("\nCharacter Stats:"); console.print(character.display_sheet())

        elif action == 'i':
            character.manage_inventory()

        elif action == 'r':
            rest_heal = randgen.get_heal(max_heal=3)-1
            character.heal(rest_heal)
            console.print(f"You rested and recovered {dsp.ctxt(f'{rest_heal}', dsp.Colors.GREEN)} health!")

        elif action == 'e':
            encounter_seed = random.random() # Random seed for encounters

            if encounter_seed < 0.05: # Fight, monster scaled on the character CR
                console.print("You found a random monster!")
                monster = Monster().generate_ranged(character, cr_range=difficulty)
                console.print(monster.display_sheet())
                if fight.fight([character, monster]) == "dead":
                    return

            elif encounter_seed < 0.2:
                gold = randgen.rand_gold(max_gold=8+int(character.level*2))
                console.print(f"You found {dsp.ctxt(f'{gold}',dsp.Colors.YELLOW)} gold!")
                character.gold += gold

            elif encounter_seed < 0.4:
                character = encounter_healing_plant(character)

            elif encounter_seed < 0.6:
                console.print("You found nothing in this peaceful world.")

            elif encounter_seed < 0.8:
                character = encounter_merchant(character)

            else:
                if encounter_monster(character) is None:
                    return

        elif debug: # DEBUG commands, only available with --debug
            if action == 'monster':
                monster = Monster().generate_ranged(character, cr_range=difficulty)
                console.print(monster.display_sheet(equipment=True, inventory=True, xp=True))

            elif action == 'level':
                level = dsp.ask_int("Enter the level you want to reach: ", 1)
                character.level = level
                console.print(f"Character leveled up to {level}!")

            elif action == 'motherload':
                gold = dsp.ask_int("Enter the amount of gold you want to add: ", 1)
                character.gold += gold
                console.print(f"Added {gold} gold to character!")

            elif action == 'xp':
                console.print("\nCharacter Stats:"); console.print(character.display_sheet())
                xp = dsp.ask_int("Enter the amount of xp you want to add: ", 1)
                character.xp += xp
                console.print(f"Added {xp} xp to character!")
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
                console.print("New Character Stats:"); console.print(character.display_sheet())

            else:
                console.print("Action not recognized. Please try again.")

        else:
            console.print("Action not recognized. Please try again.")

def encounter_merchant(character):
    console.print("You found a merchant!")
    merchant = Merchant().generate(character)
    merchant.trade(character)
    return character

def encounter_healing_plant(character):
    console.print("You found a healing plant!\n")
    some_life = randgen.get_heal()
    character.heal(some_life)
    return character

def encounter_monster(character):
    console.print("You encountered a monster!")
    monster = Monster().generate_ranged(character, cr_range=difficulty)
    if fight.fight([character, monster]) == "dead":
        return None
    return character

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="The Game - a console roguelike")
    parser.add_argument("--debug", action="store_true", help="enable debug commands in the game loop")
    args = parser.parse_args()
    main(debug=args.debug)
