import random

from inventory import LOOT, WEAPONS, ARMOR, Loot, Weapon, Armor, Item
from player import Player
from encounters import Monster, Encounter
from copy import deepcopy


class Room:

    def __init__(self, name, description, items=None,
                 monsters=None, search_area=None):

        self.name = name
        self.description = description

        self.items = items if items is not None else []
        self.monsters = monsters if monsters is not None else []

        self.search_area = search_area
        self.searched = False

    def get_choice():
        input("")



guild_start = Room(
    name = "Guild Entrance", 
    description = "This is a circular chamber. embedded in"
                 "the walls are faintly glowing spheres. "
                 "they cast a faint light in the chamber "
                 "allowing you to see. there are four exits"
                 "from this room North, South, East and West."
                 "There is a pile of what appears to be old rags"
                 " near the Southern exit",
    search_area = "pile of rags",
    monsters=None, 
    items= [deepcopy (LOOT ["copper coin"])
            for _ in range (random.randint (2,10))
    ]
      )

