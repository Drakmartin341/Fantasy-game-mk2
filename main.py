import random
import tkinter as tk

from game_gui import GameGUI
from player import Player
from archtype import warrior, wizard, rogue, cleric
from copy import deepcopy
from inventory import Item, Weapon, Armor, Loot, WEAPONS, ARMOR, LOOT

character = Player()



def title():
    print("=" * 100)
    print("\n Adventure Academy: The catacombs of Myrannar\n")
    print("=" * 100)

def instructions():
    print("\nHow to Play:\n")
    print(""" This is a text based adventure game where you will be expolring the catacombs of Myrannar. you will be able to choose direction and actions.
      at each turn you will be able to take actions including to fight monsters solve puzzles, and find treasures along the way. At any point you can check your
        stats and inventory by typing stats, or inventory. 
         You will be asked to choose and Archtype and name for your charater. the choices for archtype ar below along with a brief description.
        
        WARRIOR: A strong and durable fighter, excelling in melee combat and physical strength
        
        WIZARD: A master of the Arcane arts, capable of casting powerful spells. but while they can be powerful, they are also weak and do not do well in physical combat.
         
        ROGUE: A stealthy and agile character who excels in sneaking and disarming traps and locks.
         
        CLERIC: A holy warrior who can deal damage and heal allies, they are not as strong or durable as a fighter but they can hold their own in a fight.
          """)
    print("=" * 100)

def introduction():
    print ("=" * 100)
    print ("""\n You have come to Myrannar the city of Mages. Home to the great Academy, and the Start of the Adventurer's Guild, a world spanning organization
    that trains and assigns adventurers to quests and missions. Myrannar is also home to the world famous catacombs, a multi-level dunbgeon.
    Each level has a master key that you need to find hidden on the floor. you must defeat the floor guardian and get access to the 
    entrance to the next level before you can continue to the next floor. The catacombs are filled with monsters, traps, and puzzles
    that will test your skills and abilities.\n""")

def adv_merchant():
    print("\nThe half-Orc points to an alcove with a tall thin Elven merchant standing behind the counter polishing a dagger. He looks up as you approach")
    user_input = input("\nThe merchant says \"Welcome to my shop, I have a variety of weapons and armor for sale. What would you like to buy or sell?\" (type 'buy' or 'sell')\n")
    if user_input == "buy":
        print("\nThe merchant shows you his wares. You can buy weapons, armor, and items. You have 50 gold pieces to spend.\n")
        print("\nWeapons for sale:\n")
        for weapon in WEAPONS:
            print(f"{weapon.name}: Damage: {weapon.damage}, Durability: {weapon.durability}, Cost: {weapon.cost} gold pieces, Sell: {weapon.sell} gold pieces\n")
        print("\nArmor for sale:\n")
        for armor in ARMOR:
            print(f"{armor.name}: Defense: {armor.def_mod}, Durability: {armor.durability}, Cost: {armor.cost} gold pieces, Sell: {armor.sell} gold pieces\n")
        print("\nItems for sale:\n")
        for item in LOOT:
            print(f"{item.name}: Description: {item.description}, Cost: {item.cost} gold pieces, Sell: {item.sell} gold pieces\n")
    elif user_input == "sell":
        print("\nThe merchant says \"What would you like to sell?\" (type 'weapons', 'armor', or 'items')\n")  

    else:
        print("\nThe merchant says \"will there be anything else?\" (type 'yes' or 'no')\n")
        if user_input == "yes":
            adv_merchant()
        if user_input == "no":
            print("\nThe merchant says \"Thank you for your business, and good luck on your adventure!\"\n")

    
################################################### GUI Creation ######################################

def start_gui():

    root = tk.Tk()

    actions = {
        "north": move_north,
        "south": move_south,
        "east": move_east,
        "west": move_west,
        "attack": attack_enemy,
        "cast_spell": cast_spell,
        "use_item": use_item,
        "search": search_room,
        "run_away": run_away
    }

    gui = GameGUI(root, character, actions)

    gui.set_location(
        "Guild Entrance",
        """The platform slowly descends into the catacombs.

        You step into a circular stone chamber. Embedded
        in the walls are faintly glowing magical spheres.

        There are four exits from this chamber:
        North, South, East, and West.

        A pile of old rags lies near the southern exit."""
    )

    gui.refresh_stats()

    root.mainloop()



#########################################  GUI ACTION FUNCTIONS  ########################################

def move_north(gui):
    gui.write_log("You attempt to move North.")


def move_south(gui):
    gui.write_log("You attempt to move South.")


def move_east(gui):
    gui.write_log("You attempt to move East.")


def move_west(gui):
    gui.write_log("You attempt to move West.")


def attack_enemy(gui):
    gui.write_log("An Orc attacks you!")

    damage = 3

    gui.player.hp = max(0, gui.player.hp - damage)

    gui.write_log(f"You take {damage} points of damage!")

    if gui.player.hp == 0:
        gui.write_log("You have been defeated!")


def cast_spell(gui):
    gui.write_log("You prepare to cast a spell.")


def use_item(gui):
    gui.write_log("You search through your backpack.")


def search_room(gui):
    gui.write_log("You carefully search the room.")


def run_away(gui):
    gui.write_log("You attempt to escape!")


######################################## Main game functions and story progression ##############################
def adventure_guild():

    print("""
You step up to the registration desk of the
Adventurer's Guild.

All around you are grizzled veterans of the guild
and various groups of younger adventurers.

The air is thick with the smell of ale, blade oil,
and the faint tingle of magic.

The Half-Orc woman behind the counter looks you
up and down, grins, and says:

"Welcome to the guild! What is your name, Greeny?"
    """)

    character.get_name()

    print("""
And what specific skills and abilities do you
bring to the guild?

Are you a Warrior, Wizard, Rogue, or Cleric?
    """)

    character.get_archtype()
    character.display_stats()

    user_input = input(
        "\nWould you like to visit the merchant? (yes/no)\n"
    ).lower().strip()

    if user_input == "yes":
        adv_merchant()

    print("""
The Half-Orc woman says:

"Good luck on your adventure,
and may the gods be with you!"
    """)

    cata_entrance()

def cata_entrance():
    print("""\nAt the center of the guild hall is a raised stone dias with a wooden platform about 8 feet in diameter. the edge glows with runes
                faint but powerful magic. You step up onto the platform and it slowly begins to desend into the catacombs\n""")
    
    input("\nPress ENTER to descend into the Catacombs.\n")

    start_gui()










def main():
    title()
    instructions()
    input("\nPress ENTER to Continue\n")
    introduction()
    input("\nPress ENTER to Continue\n")
    adventure_guild()










if __name__ == "__main__":
    main()