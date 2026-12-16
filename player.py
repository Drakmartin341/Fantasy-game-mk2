import random
import archtype
import inventory
import skills
import spells

from copy import deepcopy
from archtype import level_up
from archtype import warrior, wizard, rogue, cleric
from inventory import Item, Weapon, Armor, Loot


class Player:
    def __init__ (self, name, hp, defense, armor, attack, weapon, mana, spells, skill, items):
            self.name = name
            self.archtype = archtype
            self.level = 1
            self.hp = hp
            self.defense = defense
            self.armor = armor
            self.attack = attack
            self.weapon = weapon
            self.mana = mana
            self.spells = spells
            self.skill = skill
            self.items = items
            self.gp = 25
            self.xp = 0
            self.next_level = 100
            self.xp_multiplier = 1.5

    def get_name (self):
          self.name = input ("\nWhat name shall be entered into the guilds records before you venture into the Catacombs?\n")
          print(f"\nWelome, {self.name} to the Adventurer's Guild, and good luck.\n")

    def get_archtype(self):

        while True:

            choice = input(
                "\nChoose your archetype:\n"
                "1. Warrior\n"
                "2. Wizard\n"
                "3. Rogue\n"
                "4. Cleric\n"
                "\nEnter your choice: "
            ).strip().lower()

            if choice in ("1", "warrior"):
                selected = warrior
                break

            elif choice in ("2", "wizard"):
                selected = wizard
                break

            elif choice in ("3", "rogue"):
                selected = rogue
                break

            elif choice in ("4", "cleric"):
                selected = cleric
                break

            else:
                print("Invalid selection. Please try again.")

        # Transfer archetype attributes to the player

        self.archtype = selected.name
        self.hp = selected.hp
        self.defense = selected.defense
        self.armor = selected.armor
        self.attack = selected.attack
        self.weapon = deepcopy(selected.weapon)
        self.mana = selected.mana
        self.spells = deepcopy(selected.spells)
        self.skill = selected.skill
        self.items = deepcopy(selected.items)

        print(f"\n{self.name} has chosen the {self.archtype} archetype!")

    def display_stats(self):
        print(f"\n===== {self.name} =====")
        print(f"Level: {self.level}")
        print(f"Health: {self.hp}")
        print(f"Defense: {self.defense}")
        print(f"Armor: {self.armor}")
        print(f"Attack: {self.attack}")
        print(f"Mana: {self.mana}")
        print(f"Skill: {self.skill}")
        print(f"XP: {self.xp}/{self.next_level}") 

    def att(self):
         attack = random.randint (1,20) + self.attack
         att_dmg = self.attack + self.weapon.damage



