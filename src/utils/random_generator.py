# -*- coding: utf-8 -*-
import random
import math
from enum import Enum

class Rarity(Enum):
    S = 5
    A = 4
    B = 3
    C = 2
    D = 1

    @classmethod
    def get_probability(cls):
        phi = (1+math.sqrt(5))/2
        d   = 100/sum([1/phi**i for i in range(0, 5)])
        c   = d/phi
        b   = c/phi
        a   = b/phi
        s   = a/phi
        return {
            cls.S: s,
            cls.A: a,
            cls.B: b,
            cls.C: c,
            cls.D: d
        }

def random_rarity():
    """
    Returns a random rarity based on the defined probabilities.
    """
    rarity = random.choices(
        list(Rarity.get_probability().keys()),
        weights=list(Rarity.get_probability().values()),
        k=1
    )[0]
    return rarity

def roll_d(sides):
        """
        Roll a dice with a given number of sides [1, sides].
        Returns the result of the roll.
        """
        return random.randint(1, sides)

def roll_n_d(n, sides):
    """
    Roll n dice with a given number of sides.
    Returns the result of the roll.
    """
    return sum(roll_d(sides) for _ in range(n))

def rand_gold(max_gold:int=10):
    """
    Returns a random amount of gold between 0 and max_gold, default is 10.
    """
    return random.randint(1, max_gold)

def get_heal(max_heal:int=10):
    """
    Returns a random amount of heal potion between 1 and max_heal, default is 10.
    """
    return random.randint(1, max_heal)

def generate_item(level:int = None, rarity:Rarity = None):
    from src.Object.item import Item

    return Item.generate_random_item(level = level, rarity = rarity)

def generate_equipment(level:int = None, rarity:Rarity = None, type:str = None):
    from src.Object.equipment import Equipment

    return Equipment.generate_random_equipment(level = level, rarity = rarity, type = type)