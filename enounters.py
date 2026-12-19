import random
from copy import deepcopy
import inventory



class Encounter:

    def __init__(self, name, type, hp, hp_base, defense, armor,
                 attack, weapon=None, mana=0, spells=None,
                 skills=None, loot=None, xp=0):

        self.name = name
        self.type = type

        # Health
        self.hp = hp
        self.hp_base = hp_base

        # Combat
        self.defense = defense
        self.armor = armor
        self.attack = attack
        self.weapon = weapon

        # Magic and skills
        self.mana = mana
        self.spells = spells if spells is not None else []
        self.skills = skills if skills is not None else []

        # Rewards
        self.loot = loot if loot is not None else []
        self.xp = xp

    def att_target(self, target):

        attack_roll = random.randint(1, 20) + self.attack

        # Check if the attack hits
        if attack_roll >= target.defense:

            # Calculate weapon damage
            weapon_damage = self.weapon.damage if self.weapon else 1

            damage = self.attack + weapon_damage

            # Calculate armor protection
            if isinstance(target.armor, inventory.Armor):
                armor_reduction = target.armor.def_mod
            else:
                armor_reduction = target.armor or 0

            # Calculate final damage
            final_damage = max(0, damage - armor_reduction)

            target.hp = max(0, target.hp - final_damage)

            print(f"{self.name} attacks {target.name}!")
            print(f"{final_damage} damage dealt!")

        else:
            print(f"{self.name} misses {target.name}!")

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, damage):
        self.hp = max(0, self.hp - damage)

    def give_rewards(self, player):

        # Check if monster is alive or rewards were already claimed
        if self.is_alive() or self.rewards_claimed:
            return False

        # 25% chance of dropping an equipped weapon
        if isinstance(self.weapon, inventory.Weapon):

            if random.randint(1, 100) <= 25:
                self.loot.append(deepcopy(self.weapon))

        # Award experience
        player.xp += self.xp
        print(f"You gained {self.xp} XP!")

        # Transfer loot to player
        player.items.extend(self.loot)

        for item in self.loot:
            print(f"You found {item.name}!")

        # Prevent duplicate rewards
        self.loot.clear()
        self.rewards_claimed = True

        return True



  
def generate_kobold():
    return Encounter(
        name="Kobold",
        type="Goblinoid",
        hp=random.randint (1,5),
        hp_base=5,
        defense=6,
        armor=random.randint (1,3),
        attack=random.randint (1,3),
        weapon=deepcopy(random.choice ([inventory.dagger, inventory.staff, inventory.rusty_dagger])),
        mana=0,
        spells=[],
        skills=[],
        loot=[
            deepcopy(inventory.copper_coin)
            for _ in range(random.randint(2, 20))
        ],
        xp=5
    )

def generate_goblin():
    return Encounter(
        name="Goblin",
        type="Goblinoid",
        hp=random.randint(4, 8),
        hp_base=8,
        defense=8,
        armor=random.randint(1, 3),
        attack=random.randint(2, 4),
        weapon=deepcopy(random.choice([
            inventory.dagger,
            inventory.short_sword,
            inventory.rusty_dagger
        ])),
        loot=(
            [deepcopy(inventory.copper_coin)
             for _ in range(random.randint(5, 20))]
            +
            [deepcopy(inventory.silver_coin)
             for _ in range(random.randint(0, 3))]
        ),
        xp=8
    )

def generate_orc():
    return Encounter(
        name="Orc",
        type="Goblinoid",
        hp=random.randint(8, 15),
        hp_base=15,
        defense=10,
        armor=random.randint(3, 5),
        attack=random.randint(3, 5),
        weapon=deepcopy(random.choice([
            inventory.mace,
            inventory.long_sword,
            inventory.battleaxe
        ])),
        loot=(
            [deepcopy(inventory.copper_coin)
             for _ in range(random.randint(10, 20))]
            +
            [deepcopy(inventory.silver_coin)
             for _ in range(random.randint(2, 5))]
        ),
        xp=10
    )


def generate_mimic():
    return Encounter(
        name="Mimic",
        type="Aberration",
        hp=random.randint(15, 30),
        hp_base=30,
        defense=8,
        armor=4,
        attack=random.randint(3, 10),
        weapon=deepcopy(inventory.tentacle),
        loot=(
            [deepcopy(inventory.gold_coin)
             for _ in range(random.randint(2, 20))]
            +
            [deepcopy(inventory.tiny_gem)
             for _ in range(random.randint(0, 2))]
        ),
        xp=20
    )





