import random
from player import Player

class Wiz_spell:
    def __init__(self, name, level, description, effect, power, mp_cost):
        self.name = name
        self.level = level
        self.description = description
        self.effect = effect
        self.power = power
        self.mp_cost = mp_cost

    def cast(self, player, target):

        # Check player level
        if player.level < self.level:
            print("Your level is too low to cast this spell.")
            return False

        # Check if player can cast spells
        if not player.can_cast_spells:
            print("You cannot cast spells.")
            return False

        # Check available mana
        if player.mana < self.mp_cost:
            print("You do not have enough mana!")
            return False

        # Subtract mana cost
        player.mana -= self.mp_cost

        print(f"\n{player.name} casts {self.name}!")

        # Apply the spell effect
        self.effect(self,player, target)

        return True

############################### Spell damage ###########################################

def damage_effect (spell, player, target):
    damage = spell.power * player.level
    target.hp = max(0, target.hp -damage)
    print(f"{target.name} takes {damage} from {spell.name}")

############################## Healing Spell ###########################################

def healing_effect(spell, player, target):
    healing = spell.power * player.level
    old_hp = target.hp
    target.hp = min(target.max_hp, target.hp + healing)
    print(f"{target.name} recovers {target.hp - old_hp} in health!")

############################# Defense Spell ############################################

def defense_effect(spell, player, target):
    target.defense += spell.power
    print(f"{target.name}'s defense has increased by {spell.power}")

############################# Armor Spell ###############################################

def armor_effect(spell, player, target):
    target.armor += spell.power
    print(f"{target.name}'s is encased in magical armor rasiing their armor by {spell.power}")








