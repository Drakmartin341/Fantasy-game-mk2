
class Archtype():
    def __init__ (self, name, hit_dice, defense, armor, attmod, mana, spells, skill):
        self.name = name
        self.level = 1
        self.hit_dice = hit_dice
        self.defense = defense
        self.armor = armor
        self.attmod = attmod
        self.mana = mana
        self.spells = spells
        self.skill = skill
        self.xp = 0
        self.next_level = 100
        self.xp_multiplier = 1.5

    




warrior = Archtype("Warrior", hit_dice =12, defense=8, armor=5, attmod=4, mana=5, spells=False, skill="Bash")
wizard = Archtype("Wizard", hit_dice =6, defense=2, armor=2, attmod=1, mana=30, spells=True, skill="Enchant")
rogue = Archtype("Rogue", hit_dice=8, defense=4, armor=3,  attmod=2, mana=8, spells= False, skill="disarm trap")
cleric = Archtype("Cleric", hit_dice=10, defense=6, armor=4, attmod=3, mana=20, spells=True, skill="turn undead")




        