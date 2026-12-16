# Adventure Academy: The Catacombs of Myrannar

A text-based, high-fantasy role-playing game (RPG) developed in Python using object-oriented programming (OOP). Players register with the Adventurer's Guild, select a character archetype, and prepare to explore the mysterious catacombs beneath the city of Myrannar.

**Development status:** Work in progress — character creation and the introductory merchant interface are implemented in the supplied main script. Dungeon exploration and other gameplay systems are planned or handled by modules not included in this code sample.

## Table of Contents

- [Game Overview](#game-overview)
- [Story and Setting](#story-and-setting)
- [Character Archetypes](#character-archetypes)
- [Gameplay](#gameplay)
- [Merchant System](#merchant-system)
- [Project Structure](#project-structure)
- [Installation and Running the Game](#installation-and-running-the-game)
- [Code Documentation](#code-documentation)
- [Object-Oriented Programming Concepts](#object-oriented-programming-concepts)
- [Development Roadmap](#development-roadmap)
- [Known Issues](#known-issues)

## Game Overview

The Catacombs of Myrannar is a terminal-based dungeon adventure designed around player choices, character development, combat, exploration, and resource management.

The intended objective is to explore increasingly challenging dungeon floors, discover hidden master keys, defeat floor guardians, solve puzzles, and collect treasure while surviving the dangers of the catacombs.

### Current features

- Game title, instructions, and story introduction.
- Interactive Adventurer's Guild registration.
- Character name and archetype selection through the `Player` class.
- Character statistics display through the `Player` class.
- Optional merchant visit.
- Merchant listings for weapons, armor, and miscellaneous items.
- A modular Python structure separating player, archetype, and inventory data.

## Story and Setting

Welcome to Myrannar, the City of Mages. Home to the Great Academy and the birthplace of the Adventurer's Guild, Myrannar attracts warriors, spellcasters, and fortune seekers from across the world.

Beneath the city lies a vast, multi-level dungeon known as the Catacombs of Myrannar. Its chambers are filled with forgotten treasures, dangerous monsters, ancient traps, and mysterious puzzles.

As a newly registered adventurer, you must prepare yourself for the journey below. Each dungeon floor contains a hidden master key and a powerful guardian. To descend to the next level, you must locate the key, defeat the guardian, and gain access to the next entrance.

Your choices, equipment, and character abilities will determine your success.

## Character Archetypes

Players choose one of four archetypes during guild registration. Each has a different intended playstyle.

| Archetype | Role | Strengths | Limitations |
| --- | --- | --- | --- |
| Warrior | Melee fighter | Physical strength, durability, close-range combat | Primarily focused on physical combat |
| Wizard | Arcane spellcaster | Powerful magic and spellcasting | Less effective in physical combat |
| Rogue | Stealth specialist | Agility, sneaking, disarming traps, opening locks | Relies on skill and strategy rather than brute strength |
| Cleric | Holy warrior | Healing, dealing damage, balanced combat | Less durable and physically strong than the warrior |

Archetype definitions are imported from `archtype.py`. Exact statistics and abilities are defined in that module rather than in the supplied main script.

> The project currently uses the spelling `archtype` in its Python filenames and method names. This README preserves those identifiers so they match the code.

## Gameplay

### Starting the adventure

1. Launch the game and read the instructions.
2. Press Enter to continue to the story introduction.
3. Press Enter again to visit the Adventurer's Guild.
4. Enter your character's name when prompted.
5. Select a character archetype.
6. Review your character statistics.
7. Choose whether to visit the merchant before entering the catacombs.

### Player commands

| Input | Purpose | Availability |
| --- | --- | --- |
| Enter | Continue past the introduction screens | Implemented |
| `warrior`, `wizard`, `rogue`, `cleric` | Select an archetype | Intended inputs; handled by `Player.get_archtype()` |
| `yes` / `no` | Choose whether to visit the merchant | Implemented at guild prompt |
| `buy` | View merchant inventory | Implemented |
| `sell` | Request to sell equipment or items | Partial; prompt only |
| `stats` | View character statistics during play | Advertised; global command handling not shown |
| `inventory` | View carried equipment and items | Advertised; global command handling not shown |
| Direction and action commands | Explore, fight, search, and solve puzzles | Planned; not shown in main script |

Use lowercase responses for the merchant and guild yes/no prompts, since the current code compares input directly without normalizing capitalization or whitespace.

### Intended dungeon progression

1. Enter a dungeon floor.
2. Explore rooms and passages.
3. Search for treasure and the hidden master key.
4. Fight monsters and overcome traps or puzzles.
5. Defeat the floor guardian.
6. Unlock the entrance to the next floor.
7. Repeat as the adventure becomes more challenging.

This progression describes the game design; the supplied main script does not yet implement the dungeon loop.

## Merchant System

The Adventurer's Guild contains an Elven merchant who offers weapons, armor, and miscellaneous items. The merchant is introduced through the `adv_merchant()` function.

### Inventory categories

| Category | Source | Displayed attributes |
| --- | --- | --- |
| Weapons | `WEAPONS` | Name, damage, durability, purchase cost, resale value |
| Armor | `ARMOR` | Name, defense modifier, durability, purchase cost, resale value |
| Items and loot | `LOOT` | Name, description, purchase cost, resale value |

### Gold and transactions

Gold pieces (GP) are the game's intended currency. The merchant dialogue advertises a starting budget of **50 GP**. This value is currently hard-coded in the dialogue and is not verified against the player's actual gold balance.

The current implementation displays merchandise when the player enters `buy`. It does not yet allow the player to select and purchase individual items, deduct gold, transfer equipment to the inventory, complete sales, or award resale gold.

## Project Structure

The following is the minimum project structure implied by the supplied imports. `main.py` is an assumed filename for the supplied entry-point script; rename the launch command if your file has a different name.

```text
catacombs-of-myrannar/
├── main.py          # Game entry point, story, guild, and merchant
├── player.py        # Player class and character-related methods
├── archtype.py      # Warrior, wizard, rogue, and cleric definitions
├── inventory.py     # Item, weapon, armor, and loot definitions
└── README.md        # Project documentation
```

Additional modules imported by these files may also be necessary. Their contents were not supplied with this script.

### Module responsibilities

| Module | Responsibility |
| --- | --- |
| `main.py` | Coordinates game startup and player interaction |
| `player.py` | Defines the `Player` class used for character creation and statistics |
| `archtype.py` | Provides the four archetype objects |
| `inventory.py` | Defines equipment and item classes and merchandise collections |
| `random` | Python standard library module for random values; imported but not used in this script |
| `copy` | Python standard library module providing `deepcopy`; imported but not used in this script |

## Installation and Running the Game

### Requirements

- Python 3.6 or newer for the f-string syntax in the supplied script (a currently supported Python 3 release is recommended).
- A terminal, command prompt, or Python IDE such as Visual Studio Code.
- The required local Python modules: `player.py`, `archtype.py`, and `inventory.py`, plus any dependencies they import.

No third-party packages are imported directly by the supplied script. Requirements for the other modules have not been verified.

### Launch instructions

1. Place the Python files in the same project directory.
2. Open a terminal in that directory.
3. Run the game using:

```bash
python main.py
```

If your system uses `python3` instead:

```bash
python3 main.py
```

## Code Documentation

### Global player object

```python
character = Player()
```

Creates a single player object shared by the guild and other functions that reference `character`. The `Player` constructor must support being called without arguments.

### Functions

| Function | Purpose |
| --- | --- |
| `title()` | Displays the Adventure Academy title banner |
| `instructions()` | Explains the intended game mechanics and character archetypes |
| `introduction()` | Introduces Myrannar, the Adventurer's Guild, and the catacombs |
| `adv_merchant()` | Displays merchant dialogue and lists available equipment and items |
| `adventure_guild()` | Registers the player's name, selects an archetype, displays statistics, and offers a merchant visit |
| `main()` | Controls the order of the introductory game events |

### Player methods called by the main script

| Method | Purpose |
| --- | --- |
| `character.get_name()` | Prompts the player to enter a character name |
| `character.get_archtype()` | Handles selection of a character archetype |
| `character.display_stats()` | Displays the selected character's statistics |

These methods are defined outside the supplied script, in `player.py`.

### Program flow

```mermaid
flowchart TD
    A[Start game] --> B[Display title and instructions]
    B --> C[Press Enter]
    C --> D[Display story introduction]
    D --> E[Press Enter]
    E --> F[Enter Adventurer's Guild]
    F --> G[Enter character name]
    G --> H[Select archetype]
    H --> I[Display character statistics]
    I --> J{Visit merchant?}
    J -->|yes| K[Merchant dialogue]
    J -->|no| L[Guild farewell]
    J -->|Other input| M[End of current script]
    K --> M
    L --> M
```

### Entry point

```python
if __name__ == "__main__":
    main()
```

This condition runs `main()` when the script is executed directly. Importing the script from another module does not automatically call `main()`, although the global `Player()` object is still created during import.

## Object-Oriented Programming Concepts

The project provides a practical way to learn Python OOP by building a modular RPG.

| Concept | Application in this project |
| --- | --- |
| Classes | `Player`, `Item`, `Weapon`, `Armor`, and `Loot` provide object definitions |
| Objects | `character` is an instance of the `Player` class; merchandise collections contain objects with their own attributes |
| Attributes | Equipment stores properties such as damage, durability, cost, and defense modifiers |
| Methods | Player behavior is accessed through methods such as `get_name()` and `display_stats()` |
| Modularity | Player logic, archetypes, inventory, and game flow are organized into separate Python modules |
| Encapsulation | Player-related operations are delegated to the player object instead of being implemented directly in the main game functions |

Inheritance and polymorphism could be useful for future item, monster, and character systems, but their implementation cannot be confirmed from this script alone.

## Development Roadmap

### Phase 1 — Introduction and character creation

- [x] Display game title and instructions.
- [x] Present the story introduction.
- [x] Create the player object.
- [x] Call character name and archetype selection methods.
- [x] Call the character statistics display method.

### Phase 2 — Merchant and equipment

- [x] Display weapons, armor, and items for sale.
- [x] Add initial selling dialogue.
- [ ] Display the player's actual gold balance.
- [ ] Allow the player to purchase and sell items.
- [ ] Deduct or award gold during transactions.
- [ ] Add purchased equipment to the player's inventory.
- [ ] Equip weapons and armor.
- [ ] Allow repeated shopping and validate all merchant input.

### Phase 3 — Dungeon exploration

- [ ] Implement a room-based dungeon system.
- [ ] Connect rooms using directional exits.
- [ ] Add room descriptions, searching, and hidden treasure.
- [ ] Add locks, master keys, and traps.
- [ ] Add dungeon floor transitions.

### Phase 4 — Combat and character progression

- [ ] Implement or integrate monster encounters and turn-based combat.
- [ ] Integrate archetype-specific skills and spells.
- [ ] Manage health, mana, damage, and equipment durability.
- [ ] Integrate experience points and leveling.
- [ ] Add floor guardians and combat rewards.

### Phase 5 — Game integration and polish

- [ ] Add puzzle encounters.
- [ ] Implement globally available `stats` and `inventory` commands.
- [ ] Add a continuous game loop and game-over conditions.
- [ ] Add save and load functionality.
- [ ] Test character creation, merchant transactions, combat, and dungeon progression.

Roadmap checkboxes reflect only what is visible in the supplied main script; unchecked systems may already be under development in other modules.

## Known Issues

- **Merchant branching:** The `else` in `adv_merchant()` belongs to the second `if user_input == "sell"` statement. Entering `buy` therefore displays merchandise and then also enters the `else` block. An `if` / `elif` / `else` structure would separate these choices correctly.
- **Merchant follow-up input:** The merchant asks whether the player needs anything else using `print()`, but never collects a new response with `input()`. The following checks reuse the original response.
- **Incomplete transactions:** The merchant lists merchandise and prompts for a selling category but does not complete purchases or sales.
- **Hard-coded starting gold:** The merchant advertises 50 GP rather than reading the player's actual gold attribute.
- **Input validation:** Guild and merchant prompts do not handle unexpected input consistently or normalize capitalization and whitespace.
- **Unused imports:** `random`, `deepcopy`, the four archetype objects, and the individual inventory classes are imported but not referenced directly by the supplied script.
- **Dungeon entry:** `main()` ends after guild registration and the optional merchant visit. No dungeon entry function or ongoing gameplay loop is called.
- **Unverified dependencies:** The imported modules were not supplied, so their constructors, methods, and runtime behavior have not been tested here.

---

*Adventure Academy: The Catacombs of Myrannar — a Python OOP role-playing adventure in development.*
