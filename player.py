
import random
import archtype
import inventory
import skills
import spells

from copy import deepcopy
from archtype import warrior, wizard, rogue, cleric
from inventory import Item, Weapon, Armor, Loot


class Player:

    def __init__(self, name=""):

        self.name = name
        self.archtype = None
        self.level = 1

        # Health statistics
        self.max_hp = 0
        self.hp = 0

        # Combat statistics
        self.defense = 0
        self.armor = None
        self.attack = 0
        self.weapon = None

        # Magic statistics
        self.max_mana = 0
        self.mana = 0
        self.can_cast_spells = False
        self.spells = []

        # Skills and inventory
        self.skill = None
        self.items = []
        self.gp = 50

        # Experience and leveling
        self.xp = 0
        self.next_level = 100
        self.xp_multiplier = 1.5


    #################### CHARACTER CREATION ####################

    def get_name(self):

        self.name = input(
            "\nWhat name shall be entered into the guild's "
            "records before you venture into the Catacombs?\n"
        )

        print(
            f"\nWelcome, {self.name}, to the "
            "Adventurer's Guild, and good luck.\n"
        )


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

        self.max_hp = selected.hit_dice
        self.hp = self.max_hp

        self.defense = selected.defense
        self.armor = selected.armor
        self.attack = selected.attmod
      

        self.max_mana = selected.mana
        self.mana = self.max_mana

        self.spells = deepcopy(self.can_cast_spells)
        self.skill = selected.skill

        print(
            f"\n{self.name} has chosen the "
            f"{self.archtype} archetype!"
        )


    #################### PLAYER STATISTICS ####################

    def display_stats(self):

        print(f"\n========== {self.name} ==========")
        print(f"Archetype: {self.archtype}")
        print(f"Level: {self.level}")
        print(f"Health: {self.hp}/{self.max_hp}")
        print(f"Defense: {self.defense}")
        print(f"Armor: {self.armor}")
        print(f"Attack: {self.attack}")
        if self.weapon is None:
            print("Weapon: None")
        else:
            print(f"Weapon: {self.weapon.name}")
        print(f"Mana: {self.mana}/{self.max_mana}")
        print(f"Skill: {self.skill}")
        print(f"Gold: {self.gp}")
        print(f"XP: {self.xp}/{self.next_level}")
        print("=" * 35)


    #################### COMBAT SYSTEM ####################

    def att(self, target):

        roll = random.randint(1, 20)
        attack_score = roll + self.attack

        print(f"\n{self.name} rolls a {roll}!")
        print(f"Total attack score: {attack_score}")

        if attack_score >= target.defense:

            if self.weapon is not None:
                att_dmg = self.attack + self.weapon.damage
            else:
                att_dmg = self.attack

            target.hp = max(0, target.hp - att_dmg)

            print(
                f"{self.name} hits {target.name} "
                f"for {att_dmg} damage!"
            )

            if target.hp <= 0:
                print(f"{target.name} has been defeated!")

        else:
            print(f"{self.name} missed!")

    #################### EXPERIENCE SYSTEM ####################

    def gain_xp(self, amount):

        self.xp += amount

        print(
            f"\n{self.name} gained "
            f"{amount} experience points!"
        )

        self.level_up()

    #################### LEVELING SYSTEM ####################

    def level_up(self):

        while self.xp >= self.next_level:

            self.xp -= self.next_level
            self.level += 1

            self.next_level = int(
                self.next_level * self.xp_multiplier
            )

            # Warrior stat increases

            if self.archtype.lower() == "warrior":

                self.max_hp += 5
                self.attack += 3
                self.defense += 3
                self.max_mana += 2

            # Wizard stat increases

            elif self.archtype.lower() == "wizard":

                self.max_hp += 2
                self.attack += 1
                self.defense += 1
                self.max_mana += 5

            # Rogue stat increases

            elif self.archtype.lower() == "rogue":

                self.max_hp += 3
                self.attack += 4
                self.defense += 2
                self.max_mana += 2

            # Cleric stat increases

            elif self.archtype.lower() == "cleric":

                self.max_hp += 4
                self.attack += 2
                self.defense += 2
                self.max_mana += 4

            # Restore health and mana when leveling up

            self.hp = self.max_hp
            self.mana = self.max_mana

            print("\n========== LEVEL UP ==========")
            print(f"{self.name} reached level {self.level}!")
            print(f"Maximum Health: {self.max_hp}")
            print(f"Maximum Mana: {self.max_mana}")
            print(f"Attack: {self.attack}")
            print(f"Defense: {self.defense}")
            print(f"Next level requires {self.next_level} XP.")
            print("=" * 30)

######################## EQUIPMENT SYSTEM #####################

    def equip_weapon(self, weapon):
        if weapon in self.items:
            self.weapon = weapon
            print(f"You have equipped {weapon.name}.")
        else:
            print(f"you have not equiped a wepon.")

###################### PURCHASING A WEAPON ####################

    def buy_weapon(self, weapon):

        if self.gp >= weapon.cost:

            self.gp -= weapon.cost

            purchased_weapon = deepcopy(weapon)

            self.items.append(purchased_weapon)

            print(
                f"\nYou purchased {purchased_weapon.name} "
                f"for {weapon.cost} gold."
            )

            self.equip_weapon(purchased_weapon)

        else:

            print("\nYou do not have enough gold.")
###################### ROOM SEARCHING ########################



###################### ITEM SYSTEM ###########################
    def search(self, room, output=print):

        if room.searched:
            output("\nYou have already searched this room.")
            return

        if room.search_area is None:
            output("\nThere is nothing to search.")
            return

        output (f"\nYou carefully search the {room.search_area}.")

        if room.items:

            for item in room.items:
                output (f"You found a {item.name}!")
                self.items.append(item)

            room.items.clear()

        else:
            output("You find nothing of value.")

        room.searched = True

    def heal(self, amount, output=print):
        if self.hp >= self.max_hp:
            output("you are not in need of healing")
            return False

        old_hp = self.hp

        self.hp = min(self.hp + amount, self.max_hp)
        output(f"{self.name} recovers {self.hp - old_hp} HP!")

        return True

    def mana_recover(self, amount, output=print):
        if self.mana >= self.max_mana:
            output("your mana is full")
            return False
        old_mana = self.mana

        self.mana = min(self.mana +amount, self.max_mana)
        output(f"{self.name} recovers {self.mana - old_mana} of Mana!")
        return True

    def use_item(self, item, output=print):
        if item not in self.items:
            output("you do not posses this item")
            return False

        if isinstance(item, Item):
            if item.special_effect is not None:
                if item.special_effect(self):
                    self.items.remove(item)
                    output(f"you used {item.name}.")
                    return True

            else:
                output(f"{item.special_effect}")

        else:
            output("this item cannot be consummed.")

            return False



