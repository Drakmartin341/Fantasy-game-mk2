class Encounter:
    def __init__ (self, name, type, hp, defense, armor, attack, weapon, mana, spells, skills, loot):
            self.name = name
            self.type = type
            self.hp = hp
            self.defense = defense
            self.armor = armor
            self.attack = attack
            self.weapon = weapon
            self.mana = mana
            self.spells = spells
            self.skills = skills
            self.loot = loot
            self.xp = 0



Kobold = Encounter(
    "Kobold",
    type="Goblinoid",
    hp=2,
    hp_base=10,
    defense=6,
    armor=3,
    attack=1,
    weapon=[],
    mana=0,
    spells=[],
    skills=[],
    loot=[],
)







