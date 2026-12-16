import random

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
    if user_input == "sell":
        print("\nThe merchant says \"What would you like to sell?\" (type 'weapons', 'armor', or 'items')\n")  

    else:
        print("\nThe merchant says \"will there be anything else?\" (type 'yes' or 'no')\n")
        if user_input == "yes":
            adv_merchant()
        if user_input == "no":
            print("\nThe merchant says \"Thank you for your business, and good luck on your adventure!\"\n")

    




def adventure_guild():
    print("""\nYou step up to the registration desk of the adventurer's guild. all around you are grizzled veterans of the guild and
     and various groups of younger advneturers. the air is thick with the smell of ale, blade oil, and the faint tingle of magic.
    The Half-Orc woman behind the counter looks you up and down grins and says \"Welcome to the guild, what is your name Greeny?\"\n""")
    character.get_name()

    print("\nAnd what specific skills and abilities do you bring to the guild? Are you a warrior, wizard, rogue, or cleric?\n")
    character.get_archtype()
    character.display_stats()

    user_input = input(" Now that you are registered, would you like to check out the merchant before you venture forth? (yes/no)\n")
    if user_input == "yes":
        adv_merchant()
    if user_input == "no":
        print("\nThe half-Orc woman says \"Good luck on your adventure, and may the gods be with you!\"\n")











def main():
    title()
    instructions()
    input("\nPress ENTER to Continue\n")
    introduction()
    input("\nPress ENTER to Continue\n")
    adventure_guild()










if __name__ == "__main__":
    main()