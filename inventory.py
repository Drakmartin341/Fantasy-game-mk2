import random



class Item:
    def __init__ (self, name, description, cost, sell, special_effect=None):
        self.name = name
        self.description = description
        self.cost = cost
        self.sell = sell
        self.special_effect = special_effect

lockpick = Item("Lockpick", description="A small metal tool used to pick locks.", cost=10, sell=5, special_effect="Grants +2 to disarm traps and open locks")
torch = Item("Torch", description="A wooden stick with a flame at the end, used to light dark areas.", cost=5, sell=2, special_effect="Provides light in dark areas")
rope = Item("Rope", description="A long, sturdy rope used for climbing or tying things.", cost=15, sell=7, special_effect="Can be used to climb or tie objects together")
empty_bottle = Item("Empty Bottle", description="A small glass bottle that can be filled with liquids.", cost=2, sell=1, special_effect="Can be filled with various liquids")
waterskin = Item("Waterskin", description="A container used to carry water.", cost=10, sell=5, special_effect="Can carry a significant amount of water")
rations = Item("Rations", description="A small package of food that can sustain a person for a day.", cost=20, sell=10, special_effect="Restores health and stamina when consumed")
save_scroll = Item("Save Scroll", description="A magical scroll that can be used to save your progress in the game.", cost=50, sell=25, special_effect="Allows the player to save their progress in the game")
health_vial = Item("Vial of health", description = "a small vial of red liquid that smells bitter", cost=5, sell=2, special_effect = lambda player: player.heal(5))
health_small_potion = Item("Small Health Potion", description = "A large vial of red liguid that smells bitter-sweet", cost=15, sell=5, special_effect = lambda player: player.heal(15))
health_potion_greater = Item("Greater Health Potion", description = "A flask of red liquid that smells sweet", cost = 35, sell = 25, special_effect = lambda player: player.heal(25))

ITEMS = [
    lockpick,
    torch,
    rope,
    empty_bottle,
    waterskin,
    rations,
    save_scroll,
    health_vial,
    health_small_potion,
    health_potion_greater
]


class Weapon:
    def __init__ (self, name, damage, durability, cost, sell):
        self.name = name
        self.damage = damage
        self.durability = durability
        self.cost = cost
        self.sell = sell

short_sword = Weapon("Short Sword", damage=6, durability=10, cost=15, sell=8)
staff = Weapon("Staff", damage=3, durability=10, cost=5, sell=3)
mace = Weapon("Mace", damage=5, durability=10, cost=12, sell=6)
long_sword = Weapon("Long Sword", damage=8, durability=10, cost=25, sell=15)
dagger = Weapon("Dagger", damage=4, durability=10, cost=10, sell=6)
rusty_dagger = Weapon("Rusty dagger", damage = 2, durability = 6, cost = 5, sell = 1)
battleaxe = Weapon("Battle Axe", damage=10, durability=10, cost=30, sell=20)
great_sword = Weapon("Two-handed sword", damage=15, durability= 10, cost=40, sell=30)


class Nat_weapon:
    def __init__ (self, name, damage):
        self.name = name
        self.damage = damage

bite = Nat_weapon("Bite", damage = 5)
claws = Nat_weapon("Claws", damage= 6)
tentacle = Nat_weapon("Tentacle", damage = 8)
tail = Nat_weapon("Tail", damage = 6)
acid = Nat_weapon("acid", damage = 3)

NAT_WEAPONS = [
    bite,
    claws,
    tentacle,
    tail,
    acid
]

WEAPONS = [
    short_sword,
    staff,
    mace,
    long_sword,
    dagger,
    battleaxe,
    great_sword
]


class Armor:
    def __init__ (self, name, def_mod, durability, cost, sell):
        self.name = name
        self.def_mod = def_mod
        self.durability = durability
        self.cost = cost    
        self.sell = sell

breastplate = Armor("Breastplate", def_mod=5, durability=10, cost=20, sell=10)
bracers = Armor("Bracers", def_mod=2, durability=10, cost=10, sell=5)
leather_armor = Armor("Leather Armor", def_mod=3, durability=10, cost=15, sell=8)
padded_armor = Armor("Padded Armor", def_mod=1, durability=10, cost=5, sell=3)
chainmail = Armor("Chainmail", def_mod=4, durability=10, cost=25, sell=15)
half_plate = Armor("Half Plate", def_mod=6, durability=10, cost=30, sell=20)
full_plate = Armor("Full Plate", def_mod=8, durability=10, cost=50, sell=30)
small_shield = Armor("Small Shield", def_mod=2, durability=10, cost=10, sell=5)
large_shield = Armor("Large Shield", def_mod=4, durability=10, cost=20, sell=10)

ARMOR = [
    breastplate,
    bracers,
    leather_armor,
    padded_armor,
    chainmail,
    half_plate,
    full_plate,
    small_shield,
    large_shield
]




class Loot:
    def __init__ (self, name, value):
        self.name = name
        self.value = value
tiny_gem = Loot("Tiny Gem", value=5)
copper_coin = Loot("Copper Coin", value=0.01)
silver_coin = Loot("Silver Coin", value=0.1)
gold_coin = Loot("Gold Coin", value=1)
brass_figure = Loot("Brass Figure", value=10)
Silver_figure = Loot("Silver Figure", value=50)
gold_figure = Loot("Gold Figure", value=100)
simple_necklace = Loot("Simple Necklace", value= random.randint(1,10))
silver_necklace = Loot("Silver Necklace", value= random.randint(5,15))
gold_necklace = Loot("Gold Necklace", value=20)
medium_gem = Loot("Medium Gem", value = random.randint(10, 50))

LOOT = [
    tiny_gem,
    copper_coin,
    silver_coin,
    gold_coin,
    brass_figure,
    Silver_figure,
    gold_figure,
    simple_necklace,
    silver_necklace,
    gold_necklace,
    medium_gem
]
