
class Archtype():
    def __init__ (self, name, hp, defense, armor, attack, weapon, mana, spells, skill, items):
        self.name = name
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
        self.xp = 0
        self.next_level = 100
        self.xp_multiplier = 1.5

    def level_up(self):
        self.xp -= self.next_level
        self.level += 1
        self.next_level = int(self.next_level * self.xp_multiplier)

########################## increase stats when leveling up

        # warrior stat increase

        if self.name == "Warrior":
            self.hp += 5
            self.attack += 3
            self.defense += 3
            self.mana += 2

        # Wizard stat increase

        if self.name == "Wizard":
            self.hp += 2
            self.attack += 1
            self.defense += 1
            self.mana += 5
        
        # Rogue stat increases

        elif self.name == "Rogue":
            self.hp += 3
            self.attack += 4
            self.defense += 2
            self.mana += 2

        # Cleric stat increases

        elif self.name == "Cleric":
            self.hp += 4
            self.attack += 2
            self.defense += 2
            self.mana += 4

        print(f"\n{self.name} reached level {self.level}!")
        print(f"Next level requires {self.next_level} XP.")    





warrior = Archtype("Warrior", hp=20, defense=8, armor=5, attack=6, weapon= [], mana=5, spells=[], skill="Bash", items=[])
wizard = Archtype("Wizard", hp=8, defense=2, armor=2, attack=3, weapon= [], mana=30, spells=[], skill="Enchent", items=[])
rogue = Archtype("Rogue", hp=10, defense=4, armor=3,  attack=4, weapon= [], mana=8, spells=[], skill="disarm trap", items=[])
cleric = Archtype("Cleric", hp=12, defense=6, armor=4, attack=5, weapon=[], mana=20, spells=[], skill="turn undead", items=[])




        