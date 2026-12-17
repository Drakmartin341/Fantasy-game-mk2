# Adventure Academy: The Catacombs of Myrannar

A Python-powered, high-fantasy dungeon adventure combining terminal-based storytelling, object-oriented programming (OOP), and a Tkinter graphical user interface (GUI).

**Development status:** In development · Playable introduction and GUI prototype

---

## Table of Contents

- [Game overview](#game-overview)
- [Gameplay and character archetypes](#gameplay-and-character-archetypes)
- [Features and development status](#features-and-development-status)
- [Requirements and installation](#requirements-and-installation)
- [Running the game](#running-the-game)
- [Project structure](#project-structure)
- [Game architecture](#game-architecture)
- [API documentation](#api-documentation)
- [External integration API (proposed)](#external-integration-api-proposed)
- [Development roadmap](#development-roadmap)
- [Troubleshooting and testing](#troubleshooting-and-testing)
- [Educational objectives](#educational-objectives)

## Game Overview

Welcome to Myrannar, the City of Mages, home of the great Academy and birthplace of the Adventurer's Guild. Beneath the city lies an enormous network of ancient catacombs filled with monsters, traps, magical secrets, puzzles, and forgotten treasures.

Players register with the Adventurer's Guild, choose a character archetype, optionally visit the guild merchant, and descend into the catacombs. The planned objective is to explore each dungeon floor, locate its master key, defeat its guardian, and unlock the passage to the next level.

The game begins in the Python terminal and transitions to a graphical interface when the player enters the dungeon. The current version establishes this transition and the foundation for the dungeon action system; the full dungeon campaign is not yet implemented in the supplied main program.

## Gameplay and Character Archetypes

### Starting the adventure

1. Launch the game and read the instructions and introduction.
2. Register a character name with the Adventurer's Guild.
3. Choose an archetype and review the resulting character statistics.
4. Decide whether to visit the guild merchant.
5. Press Enter to descend into the catacombs and open the GUI.
6. Use the GUI action controls to interact with the dungeon prototype.

### Character archetypes

| Archetype | Role | Strengths | Trade-offs |
| --- | --- | --- | --- |
| Warrior | Melee fighter | Physical strength, durability, close combat | Less emphasis on magic |
| Wizard | Arcane spellcaster | Powerful magical abilities | Weaker physical combat and durability |
| Rogue | Stealth specialist | Agility, traps, locks, sneaking | Specialized rather than a heavy frontline fighter |
| Cleric | Divine warrior | Healing, magic, and combat support | Less physically powerful than a Warrior |

Actual attributes, abilities, and selection behavior are defined by the `archtype.py` and `player.py` modules. This README does not assume numerical values not shown in the supplied code.

### The Adventurer's Guild merchant

The merchant is intended to provide equipment before dungeon exploration. The current `adv_merchant()` function displays weapon, armor, and item catalogs when the player enters `buy`. The text announces a starting budget of 50 gold pieces; the actual currency balance is controlled by the player module and is not checked or changed in the supplied merchant function.

Purchasing, selling, equipping, and transferring items are planned mechanics, not completed transactions in the current `main.py`.

## Features and Development Status

| Feature | Status in the supplied main program |
| --- | --- |
| Title, instructions, and narrative introduction | Implemented |
| Guild registration and archetype selection | Delegates to `Player` methods |
| Player statistics | Delegates to `Player.display_stats()` and `GameGUI.refresh_stats()` |
| Merchant catalog display | Implemented, dependent on compatible inventory collections |
| Merchant purchases and sales | Incomplete |
| Terminal-to-Tkinter transition | Implemented |
| Guild Entrance location and description | Implemented |
| Directional movement | Log messages only; no room transitions yet |
| Combat | Prototype: Attack action causes 3 HP damage to the player |
| Spellcasting, item use, searching, escaping | Log messages only in the supplied callbacks |
| Floor keys, guardians, puzzles, and progression | Planned |
| Save/load and external network API | Proposed, not implemented |

Other project modules may already contain additional mechanics. Their implementation was not included with this version of `main.py`, so this table describes only the supplied entry point and its visible integration behavior.

## Requirements and Installation

### System requirements

- Python 3 with Tkinter support (Python 3.10 or newer recommended).
- A desktop environment capable of displaying Tkinter windows.
- The local project modules listed below.
- No third-party Python packages are required by the supplied `main.py` imports. Additional project modules may have their own dependencies.

### Setup

Download or clone the project repository, then open a terminal in the project directory. Keep `main.py`, `game_gui.py`, `player.py`, `archtype.py`, and `inventory.py` together unless you have configured a different Python package layout.

Check Python and Tkinter:

```bash
python --version
python -m tkinter
```

The second command should open a small demonstration window. Close it before launching the game. On some systems, use `python3` instead of `python`. On Debian/Ubuntu, a missing Tkinter installation can usually be resolved with:

```bash
sudo apt install python3-tk
```

## Running the Game

From the project directory:

```bash
python main.py
```

Follow the terminal prompts for registration and archetype selection. After entering the catacombs, the Tkinter event loop takes over and the graphical dungeon interface opens.

> The game is not currently a GUI-only application: initial setup uses blocking terminal `input()` calls, so launch it from a terminal or an IDE with an interactive console.

## Project Structure

```text
catacombs-of-myrannar/
├── main.py          # Game entry point, story, merchant, GUI action callbacks
├── game_gui.py      # Tkinter GameGUI class
├── player.py        # Player class and character state
├── archtype.py      # Warrior, Wizard, Rogue, Cleric definitions
├── inventory.py     # Item, Weapon, Armor, Loot and equipment catalogs
└── README.md        # Project documentation
```

This layout assumes the supplied entry point is saved as `main.py`. Additional modules, such as `encounters.py`, `spells.py`, `skills.py`, and `catacombs.py`, can be connected as the game expands; they are not directly imported by this version of `main.py`.

| Module | Responsibility |
| --- | --- |
| `main.py` | Coordinates startup, story progression, merchant prompts, GUI creation, and action dispatch. |
| `game_gui.py` | Provides the graphical interface, log display, location display, and player statistics presentation. |
| `player.py` | Creates and manages the player object, character selection, and character statistics. |
| `archtype.py` | Exposes the four imported archetype objects: `warrior`, `wizard`, `rogue`, and `cleric`. |
| `inventory.py` | Exposes equipment/item classes and the `WEAPONS`, `ARMOR`, and `LOOT` catalogs. |

## Game Architecture

The project uses a shared player object and callback-driven GUI actions.

```mermaid
flowchart TD
    A[main] --> B[Title and instructions]
    B --> C[Introduction]
    C --> D[Adventure Guild]
    D --> E[Player registration and archetype]
    E --> F{Visit merchant?}
    F -->|Yes| G[Merchant catalog]
    F -->|No| H[Catacombs entrance]
    G --> H
    H --> I[start_gui]
    I --> J[Create GameGUI]
    J --> K[Tkinter event loop]
    K --> L[Action callback]
    L --> M[Update player state or game log]
    M --> K
```

`character = Player()` creates a single player object at module scope. The guild setup modifies that object, and `start_gui()` passes the same object to `GameGUI`. The intent is for the terminal portion and GUI to share the player's state rather than create independent characters.

The `if __name__ == "__main__":` guard prevents the full interactive game from launching merely because another module imports `main.py`. Importing it still loads its dependencies and constructs the global `character` object.

## API Documentation

### 1. Main program API

This section documents the existing Python application programming interface (API): functions, objects, and callback contracts that other modules can use. It does not describe a currently running web service.

All functions below are synchronous. The supplied functions do not explicitly return a value (`None` on normal completion). Interactive functions may block on terminal input, and `start_gui()` blocks in Tkinter's event loop until the window is closed.

| Function | Parameters | Behavior / side effects |
| --- | --- | --- |
| `title()` | None | Prints the game title. |
| `instructions()` | None | Prints the gameplay instructions and archetype descriptions. |
| `introduction()` | None | Prints the Myrannar setting and dungeon objective. |
| `adventure_guild()` | None | Prompts for player registration and archetype selection, optionally opens the merchant, then enters the dungeon. |
| `adv_merchant()` | None | Prompts for a merchant action and displays catalogs for `buy`. Does not complete purchases or sales. |
| `cata_entrance()` | None | Displays the descent narrative, waits for Enter, and calls `start_gui()`. |
| `start_gui()` | None | Creates the Tkinter root, registers action callbacks, initializes the Guild Entrance, refreshes stats, and starts the event loop. |
| `main()` | None | Runs the complete startup sequence. |

Example (interactive startup):

```python
from main import main

if __name__ == "__main__":
    main()
```

### 2. Player API

The following interface is used by the supplied main program. Method implementations and any additional attributes are defined in `player.py`.

| Member | Type / contract | Purpose |
| --- | --- | --- |
| `Player()` | Constructor callable without arguments | Creates the shared character. |
| `get_name()` | Method, no arguments besides `self` | Handles name registration. |
| `get_archtype()` | Method, no arguments besides `self` | Handles archetype selection. |
| `display_stats()` | Method, no arguments besides `self` | Displays character statistics in the terminal. |
| `hp` | Writable numeric attribute | Stores current hit points; the attack prototype subtracts damage and clamps it to zero. |

The spelling `archtype` is intentional here to match the existing code. Rename it only if you update all dependent imports and method calls consistently.

Example:

```python
from player import Player

character = Player()
character.get_name()
character.get_archtype()
character.display_stats()
```

### 3. GameGUI API

The following interface is required by `main.py`. The actual implementation of `GameGUI` was not supplied, so these are call-site contracts, not verified complete class documentation.

| Member | Parameters / contract | Purpose |
| --- | --- | --- |
| `GameGUI(root, player, actions)` | Tkinter root, player object, dictionary of action callbacks | Constructs the game interface. |
| `set_location(name, description)` | Two strings | Displays a room name and narrative description. |
| `write_log(message)` | String | Appends a message to the game's narrative/action log. |
| `refresh_stats()` | No arguments besides `self` | Refreshes the visible character statistics. |
| `player` | Reference to the shared player object | Gives callbacks access to current character state. |

Example of an isolated GUI integration:

```python
import tkinter as tk
from game_gui import GameGUI
from player import Player
from main import search_room

character = Player()
character.get_name()
character.get_archtype()

root = tk.Tk()
actions = {"search": search_room}
# Supply the remaining action keys if GameGUI requires them.
gui = GameGUI(root, character, actions)
gui.set_location("Guild Entrance", "A circular chamber lit by magical spheres.")
gui.refresh_stats()
root.mainloop()
```

### 4. GUI Action Callback API

`start_gui()` registers actions using a dictionary of function references. Each callback accepts one argument: the active `GameGUI` instance. The callbacks have no explicit return value and communicate by changing state or writing to the GUI log.

```python
actions = {
    "north": move_north,
    "south": move_south,
    "east": move_east,
    "west": move_west,
    "attack": attack_enemy,
    "cast_spell": cast_spell,
    "use_item": use_item,
    "search": search_room,
    "run_away": run_away,
}
```

| Action key | Callback signature | Current behavior |
| --- | --- | --- |
| `north` | `move_north(gui)` | Logs an attempt to move north. |
| `south` | `move_south(gui)` | Logs an attempt to move south. |
| `east` | `move_east(gui)` | Logs an attempt to move east. |
| `west` | `move_west(gui)` | Logs an attempt to move west. |
| `attack` | `attack_enemy(gui)` | Logs an Orc attack, subtracts 3 HP from the player, and logs defeat if HP reaches zero. |
| `cast_spell` | `cast_spell(gui)` | Logs spell preparation; no spell is resolved. |
| `use_item` | `use_item(gui)` | Logs a backpack search; no item is consumed. |
| `search` | `search_room(gui)` | Logs a room search; no items are awarded. |
| `run_away` | `run_away(gui)` | Logs an escape attempt; no location change occurs. |

#### Calling an action

If `GameGUI` does not already contain an action dispatcher, the following is an example of a method that could be added to the class. This is a suggested integration, not a method verified to exist in the current GUI module.

```python
def dispatch_action(self, action_name):
    callback = self.actions.get(action_name)

    if callback is None:
        self.write_log(f"Unknown action: {action_name}")
        return

    callback(self)
    self.refresh_stats()
```

This example assumes the GUI constructor stores `self.actions = actions`. A Tkinter button can then use `command=lambda: self.dispatch_action("attack")`. Pass the function reference or a lambda, rather than immediately calling the function while creating the button.

#### Adding an action

Define a callback that accepts the GUI instance, then register it in the `actions` dictionary and bind a GUI control to the new key.

```python
def inspect_room(gui):
    gui.write_log("You inspect the chamber for hidden passages.")

# Add inside start_gui(), before constructing GameGUI:
actions["inspect"] = inspect_room
```

The new action requires a matching GUI control or another caller. Its effect is currently just a log message.

### 5. Inventory API

The merchant imports the following names from `inventory.py`:

| Export | Expected use in this version |
| --- | --- |
| `Item` | Item class; imported but not instantiated in `main.py`. |
| `Weapon` | Weapon class; imported but not instantiated in `main.py`. |
| `Armor` | Armor class; imported but not instantiated in `main.py`. |
| `Loot` | Loot class; imported but not instantiated in `main.py`. |
| `WEAPONS` | Iterable of weapon objects for the catalog. |
| `ARMOR` | Iterable of armor objects for the catalog. |
| `LOOT` | Iterable of item/loot objects for the catalog. |

Required catalog object attributes (as accessed by `adv_merchant()`):

| Catalog | Required attributes |
| --- | --- |
| Weapons | `name`, `damage`, `durability`, `cost`, `sell` |
| Armor | `name`, `def_mod`, `durability`, `cost`, `sell` |
| Loot | `name`, `description`, `cost`, `sell` |

The loops currently assume iteration returns objects. If the catalogs are dictionaries keyed by item name, iterate over `.values()` instead. For example:

```python
for weapon in WEAPONS.values():  # Only if WEAPONS is a dictionary
    print(weapon.name, weapon.cost)
```

When purchase logic is implemented, `deepcopy()` can be useful for creating independent equipment instances so durability changes do not modify a shared catalog template. It is imported but not used in the current `main.py`.

### 6. Archetype API

```python
from archtype import warrior, wizard, rogue, cleric
```

These names must be available in the archetype module for `main.py` to import successfully. The current entry point delegates archetype selection to `character.get_archtype()`; it does not directly read the archetype objects' fields.

## External Integration API (Proposed)

The current game is a local desktop application. It does **not** implement HTTP routes, authentication, JSON persistence, a server, or a public API endpoint. No API key is required to launch the supplied program.

A future REST API could allow a web client, companion application, classroom dashboard, or alternative GUI to interact with the same game engine. The following is a suggested contract for that future implementation, not a list of live endpoints.

### Proposed architecture

```mermaid
flowchart LR
    A[Tkinter client] --> C[Shared game engine]
    B[REST API server] --> C
    D[Web or mobile client] --> B
    C --> E[Player and game state]
    C --> F[Rooms and encounters]
    C --> G[Inventory and spells]
```

Extract gameplay rules from GUI-specific callbacks into an interface-independent engine first. Both the local GUI and the HTTP API can then invoke the same engine methods without duplicating combat, inventory, or movement logic. For multiple players, maintain isolated game sessions rather than exposing the current global player object.

### Proposed endpoints (API v1)

An example development base URL, once a local server has been implemented, is `http://127.0.0.1:8000/api/v1`.

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `POST` | `/games` | Create a game session and choose an archetype. |
| `GET` | `/games/{game_id}/player` | Retrieve player statistics. |
| `GET` | `/games/{game_id}/location` | Retrieve room description and available exits. |
| `GET` | `/games/{game_id}/inventory` | Retrieve equipment and carried items. |
| `GET` | `/games/{game_id}/actions` | List currently available actions. |
| `POST` | `/games/{game_id}/actions` | Execute a movement, combat, spell, search, or item action. |
| `GET` | `/games/{game_id}/merchant` | Retrieve merchant catalog when accessible. |
| `POST` | `/games/{game_id}/merchant/buy` | Purchase an available item when funds permit. |
| `POST` | `/games/{game_id}/merchant/sell` | Sell an owned item. |
| `POST` | `/games/{game_id}/save` | Persist a game session. |

### Example: create a game session

Request: `POST /api/v1/games`

```json
{
  "name": "Aldric",
  "archetype": "warrior"
}
```

Illustrative response (`201 Created`):

```json
{
  "game_id": "game_001",
  "player": {
    "name": "Aldric",
    "archetype": "warrior",
    "level": 1,
    "hp": 12,
    "max_hp": 12,
    "gold": 50
  },
  "location": "Guild Entrance"
}
```

Example statistics are illustrative, not verified defaults. The proposed API uses `archetype` and `gold` as external field names regardless of the internal Python naming convention.

### Example: execute an action

Request: `POST /api/v1/games/game_001/actions`

```json
{
  "action": "search"
}
```

Illustrative response (`200 OK`):

```json
{
  "success": true,
  "action": "search",
  "message": "You carefully search the room.",
  "location": "Guild Entrance",
  "player": {
    "hp": 12,
    "max_hp": 12,
    "gold": 50
  },
  "events": []
}
```

Future actions can accept additional parameters, such as `target_id`, `spell_id`, or `item_id`, where appropriate. The server should validate these parameters and determine action outcomes itself.

### Proposed HTTP response codes

| Code | Meaning |
| --- | --- |
| `200 OK` | Request completed successfully. |
| `201 Created` | Game session created. |
| `400 Bad Request` | Invalid action or request data. |
| `401 Unauthorized` | Authentication required for a protected endpoint. |
| `403 Forbidden` | Caller is not permitted to access this session or resource. |
| `404 Not Found` | Game session or requested resource not found. |
| `409 Conflict` | Action conflicts with current game state. |
| `422 Unprocessable Content` | Request failed field validation. |
| `500 Internal Server Error` | Unexpected server error. |

### External API implementation guidelines

- Consider FastAPI or Flask for a future HTTP server; neither is required by the current game.
- Separate game rules from Tkinter widgets, terminal input, and print statements.
- Use stable IDs for rooms, items, encounters, and spells, and return JSON-serializable data.
- Validate actions, permissions, item ownership, currency, and current game state on the server.
- Isolate player sessions and serialize concurrent state-changing actions for each session.
- Add authentication, authorization, HTTPS, rate limiting, and appropriate persistence before exposing a server publicly. Do not store secrets in source control.
- Keep Tkinter widget operations on the GUI thread; network requests should not block the interface.
- Add automated tests and generate OpenAPI documentation once the server routes exist.

## Development Roadmap

- [ ] Complete the merchant purchasing, selling, and gold balance system.
- [ ] Connect inventory display, equipment selection, and item usage.
- [ ] Define dungeon rooms and connect directional exits.
- [ ] Add room search mechanics, treasure discovery, traps, and puzzles.
- [ ] Connect encounter objects to the player combat system.
- [ ] Replace the attack prototype with player/enemy turns and damage resolution.
- [ ] Implement spellcasting, mana costs, and archetype-specific skills.
- [ ] Refresh player statistics after each state-changing action and enforce defeat/game-over rules.
- [ ] Add floor keys, guardians, and dungeon level progression.
- [ ] Implement save/load functionality and automated tests.
- [ ] Extract a reusable game engine and implement the proposed external API if needed.

## Troubleshooting and Testing

### Common issues

| Problem | What to check |
| --- | --- |
| `ModuleNotFoundError` | Confirm all local modules are available and run from the project directory. |
| Tkinter import or display error | Run `python -m tkinter` and check the desktop environment. |
| Program appears to stop before the GUI opens | Check the terminal for a pending `input()` prompt. |
| Merchant produces a string attribute error | Verify whether catalog iteration yields objects or dictionary keys. |
| Player HP changes but the stats panel does not | Confirm the GUI refreshes statistics after dispatching an action. |
| Movement or search does not change the dungeon | The current callbacks only write messages; connect them to room logic. |
| Attack damages the player instead of the Orc | This is the behavior of the current demonstration callback, not a full player attack implementation. |
| Circular import | Keep the GUI independent of the main entry point; pass callbacks and state into it. |

### Suggested smoke tests

1. Launch from the terminal and verify the introduction advances after Enter.
2. Register a character and verify archetype selection and displayed statistics.
3. Visit the merchant and verify that each catalog prints without an attribute error.
4. Confirm the GUI opens at the Guild Entrance and retains the registered character.
5. Trigger each of the nine action callbacks and verify the corresponding log output.
6. Trigger Attack and verify that HP decreases by 3 (or to zero if less than 3 HP remains), without becoming negative. Verify that the GUI displays the change if automatic refresh is implemented.
7. Close the GUI and confirm the process exits normally.

The project source files other than the supplied entry point were not available for execution, so these are recommended tests rather than reported passing test results.

## Educational Objectives

The Catacombs of Myrannar provides a practical project for learning Python software development through game design:

- Object-oriented programming: classes, objects, attributes, methods, and composition.
- Modular programming: dividing responsibilities among separate Python files.
- Event-driven programming: Tkinter buttons, callbacks, and event loops.
- Data structures: dictionaries, collections, inventory, and room connections.
- Game logic: conditional decisions, state management, random encounters, and combat.
- Software architecture: separating presentation, game rules, and persistent data.
- API design: defining stable interfaces and integrating independent application components.

---

**Project:** Adventure Academy — The Catacombs of Myrannar  
**Genre:** High-fantasy dungeon exploration / role-playing game  
**Language:** Python 3  
**Interface:** Terminal and Tkinter  
**License:** Not specified. Add a license before distributing the project if appropriate.

*Register with the Guild. Descend into the darkness. Discover what lies beneath Myrannar.*
