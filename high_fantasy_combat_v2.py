"""Legends of Ash and Steel v2 - an OOP fantasy combat teaching project.

Upgrades:
  2. Weapons and armor as objects with bonuses, rarity and durability.
  4. Enemy AI that chooses attacks, powerful abilities, and defense.
  6. Speed-based initiative rolled anew each combat round.

Run with: python high_fantasy_combat_v2.py
Requires Python 3.9+ and no external packages.
"""

import random


# ============================================================
# 1. EQUIPMENT - inheritance and composition
# ============================================================
class Equipment:
    """Common data and behavior shared by weapons and armor."""

    def __init__(self, name, rarity, durability, speed_modifier=0):
        if durability <= 0:
            raise ValueError("Equipment must have positive maximum durability.")
        self.name = name
        self.rarity = rarity
        self.max_durability = durability
        self.durability = durability
        self.speed_modifier = speed_modifier

    @property
    def usable(self):
        return self.durability > 0

    @property
    def speed_bonus(self):
        return self.speed_modifier if self.usable else 0

    def wear(self, amount=1):
        """Reduce durability; announce a break exactly once."""
        if not self.usable:
            return
        self.durability = max(0, self.durability - amount)
        if self.durability == 0:
            print(f"  !! {self.name} has broken and gives no bonuses!")

    def repair(self, amount=8):
        """Restore durability without going over the maximum."""
        restored = min(amount, self.max_durability - self.durability)
        self.durability += restored
        return restored

    def details(self):
        condition = f"{self.durability}/{self.max_durability} durability"
        if not self.usable:
            condition += " [BROKEN]"
        return (f"{self.name} [{self.rarity}] - {condition}, "
                f"speed {self.speed_modifier:+d}")


class Weapon(Equipment):
    def __init__(self, name, rarity, bonus_attack, durability,
                 speed_modifier=0):
        super().__init__(name, rarity, durability, speed_modifier)
        self.bonus_attack = bonus_attack

    @property
    def attack_bonus(self):
        return self.bonus_attack if self.usable else 0

    def details(self):
        return f"{super().details()}, attack +{self.bonus_attack}"


class Armor(Equipment):
    def __init__(self, name, rarity, bonus_defense, durability,
                 speed_modifier=0):
        super().__init__(name, rarity, durability, speed_modifier)
        self.bonus_defense = bonus_defense

    @property
    def defense_bonus(self):
        return self.bonus_defense if self.usable else 0

    def details(self):
        return f"{super().details()}, defense +{self.bonus_defense}"


# ============================================================
# 2. CHARACTERS - shared attributes and behavior
# ============================================================
class Character:
    def __init__(self, name, max_hp, attack, defense, speed,
                 max_energy=0, energy_name="Energy"):
        self.name = name
        self.max_hp = max_hp
        self.hp = max_hp
        self.base_attack = attack
        self.base_defense = defense
        self.base_speed = speed
        self.max_energy = max_energy
        self.energy = max_energy
        self.energy_name = energy_name
        self.guarding = False
        self.poison_turns = 0
        self.weapon = None
        self.armor = None

    @property
    def attack(self):
        bonus = self.weapon.attack_bonus if self.weapon else 0
        return self.base_attack + bonus

    @property
    def defense(self):
        bonus = self.armor.defense_bonus if self.armor else 0
        return self.base_defense + bonus

    @property
    def speed(self):
        weapon_speed = self.weapon.speed_bonus if self.weapon else 0
        armor_speed = self.armor.speed_bonus if self.armor else 0
        return max(1, self.base_speed + weapon_speed + armor_speed)

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, raw_damage, ignore_defense=False):
        """Incoming physical attacks wear armor; magic bypasses armor.

        Defense works for the hit that breaks the armor. Guard cuts the
        next hit in half, whether magical or physical.
        """
        if not self.is_alive():
            return 0
        protection = 0 if ignore_defense else self.defense
        damage = max(1, raw_damage - protection)
        if self.guarding:
            damage = max(1, (damage + 1) // 2)
            self.guarding = False
            print(f"  {self.name}'s guard absorbs some of the impact!")
        actual_damage = min(self.hp, damage)
        self.hp -= actual_damage
        if not ignore_defense and self.armor:
            self.armor.wear()
        return actual_damage

    def use_weapon(self):
        """An equipped weapon wears whenever used for a melee attack."""
        if self.weapon:
            self.weapon.wear()

    def basic_attack(self, target):
        raw_damage = self.attack + random.randint(-2, 2)
        damage = target.take_damage(raw_damage)
        self.use_weapon()
        print(f"{self.name} attacks {target.name} for {damage} damage!")

    def start_turn(self):
        """Poison occurs right before this character gets to act."""
        if self.poison_turns > 0 and self.is_alive():
            damage = min(self.hp, 5)
            self.hp -= damage
            self.poison_turns -= 1
            print(f"{self.name} takes {damage} poison damage! "
                  f"({self.poison_turns} poisoned turns left)")

    def heal(self, amount):
        restored = min(amount, self.max_hp - self.hp)
        self.hp += restored
        return restored


class Hero(Character):
    special_name = "Unassigned Skill"
    special_cost = 0

    def __init__(self, name, max_hp, attack, defense, speed,
                 max_energy, energy_name):
        super().__init__(name, max_hp, attack, defense, speed,
                         max_energy, energy_name)
        self.potions = 3
        self.repair_kits = 2
        self.weapons = []
        self.armors = []

    def add_weapon(self, weapon):
        self.weapons.append(weapon)
        if self.weapon is None:
            self.weapon = weapon

    def add_armor(self, armor):
        self.armors.append(armor)
        if self.armor is None:
            self.armor = armor

    def pay_skill_cost(self):
        if self.energy < self.special_cost:
            print(f"Not enough {self.energy_name.lower()}! "
                  f"You need {self.special_cost}.")
            return False
        self.energy -= self.special_cost
        return True

    def use_special(self, target):
        raise NotImplementedError("Hero subclasses must define use_special().")


class Warrior(Hero):
    special_name = "Titan Cleave"
    special_cost = 7

    def __init__(self, name):
        super().__init__(name, 110, 16, 5, 6, 23, "Stamina")
        self.add_weapon(Weapon("Knight's Greatsword", "Common", 4, 14, -1))
        self.add_weapon(Weapon("Balanced Blade", "Common", 2, 16, +1))
        self.add_armor(Armor("Steel Chainmail", "Common", 3, 12, -2))
        self.add_armor(Armor("Traveling Leathers", "Common", 1, 15, +1))

    def use_special(self, target):
        if not self.pay_skill_cost():
            return False
        damage = target.take_damage(self.attack * 2 + random.randint(0, 5))
        self.use_weapon()
        print(f"{self.name} uses Titan Cleave for {damage} damage!")
        return True


class Mage(Hero):
    special_name = "Arcane Fireball"
    special_cost = 10

    def __init__(self, name):
        super().__init__(name, 80, 11, 2, 7, 36, "Mana")
        self.add_weapon(Weapon("Runed Staff", "Common", 2, 14))
        self.add_weapon(Weapon("Spellblade", "Uncommon", 4, 11, -1))
        self.add_armor(Armor("Apprentice Robes", "Common", 1, 11, +1))
        self.add_armor(Armor("Reinforced Cloak", "Common", 2, 14, -1))

    def use_special(self, target):
        if not self.pay_skill_cost():
            return False
        damage = target.take_damage(random.randint(25, 33),
                                    ignore_defense=True)
        # Casting a spell does not wear the mage's melee weapon.
        print(f"{self.name} casts Arcane Fireball for {damage} damage!")
        return True


class Rogue(Hero):
    special_name = "Venom Dagger"
    special_cost = 8

    def __init__(self, name):
        super().__init__(name, 92, 14, 3, 10, 27, "Stamina")
        self.add_weapon(Weapon("Twin Daggers", "Common", 3, 13, +2))
        self.add_weapon(Weapon("Short Sword", "Common", 4, 15, -1))
        self.add_armor(Armor("Shadow Leathers", "Common", 2, 13, +1))
        self.add_armor(Armor("Padded Coat", "Common", 1, 17))

    def use_special(self, target):
        if not self.pay_skill_cost():
            return False
        damage = target.take_damage(self.attack + random.randint(6, 10))
        self.use_weapon()
        if target.is_alive():
            target.poison_turns = max(target.poison_turns, 2)
            print(f"{self.name} uses Venom Dagger for {damage} damage "
                  "and poisons the target for 2 turns!")
        else:
            print(f"{self.name} uses Venom Dagger for {damage} damage!")
        return True


# ============================================================
# 3. ENEMY AI - decisions are methods that subclasses override
# ============================================================
class Enemy(Character):
    special_name = "Heavy Strike"
    special_cost = 6

    def health_ratio(self):
        return self.hp / self.max_hp

    def can_special(self):
        return self.energy >= self.special_cost

    def choose_action(self, hero):
        """Default tactical policy: protect self or finish weak targets."""
        if self.health_ratio() <= 0.35 and not self.guarding:
            if random.random() < 0.60:
                return "guard"
        if self.can_special() and hero.hp <= hero.max_hp * 0.30:
            return "special"
        if self.can_special() and random.random() < 0.35:
            return "special"
        return "attack"

    def special_attack(self, hero):
        self.energy -= self.special_cost
        damage = hero.take_damage(self.attack + 6)
        print(f"{self.name} uses {self.special_name} for {damage} damage!")

    def take_turn(self, hero):
        """Execute the selected AI action; Battle needn't know its rules."""
        action = self.choose_action(hero)
        if action == "guard":
            self.guarding = True
            print(f"{self.name} braces for the next attack!")
        elif action == "special" and self.can_special():
            self.special_attack(hero)
        else:
            self.basic_attack(hero)


class Goblin(Enemy):
    special_name = "Jagged Knife"
    special_cost = 5

    def __init__(self):
        super().__init__("Goblin Scout", 42, 10, 1, 9, 10, "Stamina")

    # The Goblin uses Enemy.choose_action() unchanged.
    def special_attack(self, hero):
        self.energy -= self.special_cost
        damage = hero.take_damage(self.attack + 4)
        print(f"{self.name} lunges with a Jagged Knife: {damage} damage!")


class Orc(Enemy):
    special_name = "Crushing Blow"
    special_cost = 7

    def __init__(self):
        super().__init__("Orc Warlord", 67, 14, 3, 5, 14, "Stamina")

    def choose_action(self, hero):
        # Aggressive AI: finish wounded heroes before playing defense.
        if self.can_special() and hero.hp <= hero.max_hp * 0.45:
            return "special"
        if self.health_ratio() <= 0.25 and not self.guarding:
            return "guard"
        if self.can_special() and random.random() < 0.50:
            return "special"
        return "attack"

    def special_attack(self, hero):
        self.energy -= self.special_cost
        damage = hero.take_damage(self.attack + 7)
        print(f"{self.name} performs Crushing Blow: {damage} damage!")


class Dragon(Enemy):
    special_name = "Dragonfire"
    special_cost = 8

    def __init__(self):
        super().__init__("Ashwing the Dragon", 99, 18, 5, 8, 24, "Fury")

    def choose_action(self, hero):
        # Dragonfire bypasses physical armor, so use it on armored heroes.
        if self.can_special() and hero.defense >= 6:
            return "special"
        if self.health_ratio() <= 0.30 and not self.guarding:
            if random.random() < 0.40:
                return "guard"
        if self.can_special() and random.random() < 0.50:
            return "special"
        return "attack"

    def special_attack(self, hero):
        self.energy -= self.special_cost
        damage = hero.take_damage(random.randint(19, 25),
                                  ignore_defense=True)
        print(f"{self.name} unleashes Dragonfire: {damage} damage! "
              "(ignores armor)")


# ============================================================
# 4. BATTLE - initiative changes the order every round
# ============================================================
class Battle:
    def __init__(self, hero, enemy):
        self.hero = hero
        self.enemy = enemy
        self.round_number = 0

    def show_status(self):
        h, e = self.hero, self.enemy
        print(f"\n{h.name}: {h.hp}/{h.max_hp} HP | "
              f"{h.energy}/{h.max_energy} {h.energy_name} | "
              f"ATK {h.attack} DEF {h.defense} SPD {h.speed} | "
              f"Potions {h.potions}")
        print(f"{e.name}: {e.hp}/{e.max_hp} HP | "
              f"ATK {e.attack} DEF {e.defense} SPD {e.speed}"
              + (f" | Poison: {e.poison_turns} turns" if e.poison_turns else ""))
        if h.weapon:
            print(f"Weapon: {h.weapon.name} "
                  f"({h.weapon.durability}/{h.weapon.max_durability})")
        if h.armor:
            print(f"Armor:  {h.armor.name} "
                  f"({h.armor.durability}/{h.armor.max_durability})")

    def roll_initiative(self):
        """Each character rolls 1d6 + current speed at round start."""
        h_roll = random.randint(1, 6)
        e_roll = random.randint(1, 6)
        hero_total = self.hero.speed + h_roll
        enemy_total = self.enemy.speed + e_roll
        print(f"Initiative: {self.hero.name} {self.hero.speed}+{h_roll}="
              f"{hero_total}, {self.enemy.name} {self.enemy.speed}+"
              f"{e_roll}={enemy_total}")
        # Heroes win ties; this also makes combat deterministic on equal rolls.
        if hero_total >= enemy_total:
            return (self.hero, self.enemy)
        return (self.enemy, self.hero)

    def player_turn(self):
        while True:
            self.show_status()
            print("\n1. Basic attack")
            print(f"2. {self.hero.special_name} "
                  f"({self.hero.special_cost} {self.hero.energy_name})")
            print("3. Guard (halve the next hit)")
            print("4. Drink a healing potion (+35 HP)")
            print("0. Quit")
            choice = input("Your action: ").strip()
            if choice == "1":
                self.hero.basic_attack(self.enemy)
                return True
            if choice == "2":
                if self.hero.use_special(self.enemy):
                    return True
            elif choice == "3":
                self.hero.guarding = True
                print(f"{self.hero.name} adopts a defensive stance!")
                return True
            elif choice == "4":
                if self.hero.potions <= 0:
                    print("You have no healing potions.")
                elif self.hero.hp == self.hero.max_hp:
                    print("Your health is already full.")
                else:
                    self.hero.potions -= 1
                    restored = self.hero.heal(35)
                    print(f"You recover {restored} HP.")
                    return True
            elif choice == "0":
                return False
            else:
                print("Choose 0, 1, 2, 3, or 4.")
            # Invalid actions never use up a turn.

    def run(self):
        print(f"\n=== A wild {self.enemy.name} appears! ===")
        while self.hero.is_alive() and self.enemy.is_alive():
            self.round_number += 1
            print(f"\n--- Round {self.round_number} ---")
            order = self.roll_initiative()
            for actor in order:
                if not (self.hero.is_alive() and self.enemy.is_alive()):
                    break
                actor.start_turn()
                if not actor.is_alive():
                    break  # Poison may defeat a character before their action.
                if actor is self.hero:
                    if not self.player_turn():
                        return "quit"
                else:
                    self.enemy.take_turn(self.hero)
        if self.hero.is_alive():
            print(f"\nVictory! {self.enemy.name} was defeated.")
            return "won"
        print(f"\nDefeat! {self.hero.name} has fallen.")
        return "lost"


# ============================================================
# 5. CAMP - inventory management, equipping, repair and loot
# ============================================================
def equip_menu(hero, items, kind):
    """Player picks an owned weapon or armor, rather than creating it."""
    while True:
        print(f"\n-- Select {kind} --")
        for index, item in enumerate(items, 1):
            equipped = " [EQUIPPED]" if item is getattr(hero, kind) else ""
            print(f"{index}. {item.details()}{equipped}")
        print("0. Back")
        choice = input("Choose item: ").strip()
        if choice == "0":
            return
        if choice.isdigit() and 1 <= int(choice) <= len(items):
            item = items[int(choice) - 1]
            setattr(hero, kind, item)
            print(f"Equipped {item.name}. "
                  f"ATK {hero.attack} DEF {hero.defense} SPD {hero.speed}")
            return
        print("Choose one of the numbered items.")


def camp(hero):
    """Equipment changes and repairs happen between encounters."""
    while True:
        print(f"\n=== CAMP: {hero.name} ===")
        print(f"HP {hero.hp}/{hero.max_hp} | "
              f"ATK {hero.attack} DEF {hero.defense} SPD {hero.speed} | "
              f"Repair kits: {hero.repair_kits}")
        print(f"Weapon: {hero.weapon.details() if hero.weapon else 'None'}")
        print(f"Armor:  {hero.armor.details() if hero.armor else 'None'}")
        print("1. Equip weapon")
        print("2. Equip armor")
        print("3. Repair equipped gear (1 kit restores 8 durability each)")
        print("4. Begin next encounter")
        choice = input("Camp action: ").strip()
        if choice == "1":
            equip_menu(hero, hero.weapons, "weapon")
        elif choice == "2":
            equip_menu(hero, hero.armors, "armor")
        elif choice == "3":
            damaged = [item for item in (hero.weapon, hero.armor)
                       if item and item.durability < item.max_durability]
            if hero.repair_kits <= 0:
                print("You have no repair kits left.")
            elif not damaged:
                print("Your equipped gear is already fully repaired.")
            else:
                hero.repair_kits -= 1
                for item in damaged:
                    print(f"Repaired {item.name}: +{item.repair(8)} durability.")
        elif choice == "4":
            return
        else:
            print("Choose 1, 2, 3, or 4.")


def earn_loot(hero, encounter):
    """Every hero receives the same loot pool but chooses what to use."""
    if encounter == 1:
        new_weapon = Weapon("Moonsteel Saber", "Uncommon", 5, 13, +1)
        new_armor = Armor("Ranger's Jerkin", "Uncommon", 3, 13, +1)
    else:
        new_weapon = Weapon("Stormforged Hammer", "Rare", 8, 16, -2)
        new_armor = Armor("Warlord Plate", "Rare", 6, 18, -3)
    hero.add_weapon(new_weapon)
    hero.add_armor(new_armor)
    print(f"\nLoot found: {new_weapon.name} and {new_armor.name}!")
    print("You can equip them at your next camp.")


def main():
    print("=== LEGENDS OF ASH AND STEEL - OOP EDITION v2 ===")
    print("Choose a hero: 1. Warrior  2. Mage  3. Rogue")
    hero_types = {"1": Warrior, "2": Mage, "3": Rogue}
    while True:
        choice = input("Class (1/2/3): ").strip()
        if choice in hero_types:
            break
        print("Please choose 1, 2, or 3.")
    name = input("Hero name: ").strip() or "Aerin"
    hero = hero_types[choice](name)

    # A hero object survives between battles; enemy objects are newly created.
    for encounter, enemy_type in enumerate((Goblin, Orc, Dragon), start=1):
        camp(hero)
        outcome = Battle(hero, enemy_type()).run()
        if outcome == "quit":
            print("You leave the adventure for another day.")
            return
        if outcome == "lost":
            print("The kingdom will remember your courage.")
            return
        if encounter < 3:
            hp_restored = hero.heal(30)
            energy_restored = min(12, hero.max_energy - hero.energy)
            hero.energy += energy_restored
            hero.potions += 1
            earn_loot(hero, encounter)
            print(f"Rest: +{hp_restored} HP, +{energy_restored} "
                  f"{hero.energy_name}, +1 potion.")
    print("\nYou have slain Ashwing and saved the kingdom!")


if __name__ == "__main__":
    main()
