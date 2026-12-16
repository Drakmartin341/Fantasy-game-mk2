"""Tkinter interface for Adventure Academy: The Catacombs of Myrannar.

Run this file directly to preview the GUI with sample player data.
In your game, import GameGUI and pass your existing Player object and callbacks.
"""
import tkinter as tk
from tkinter import ttk
from types import SimpleNamespace


# Change these colors to customize the fantasy theme.
BG = "#191713"
PANEL = "#29251e"
LOG_BG = "#201d18"
GOLD = "#d6b46a"
TEXT = "#eee5d2"
MUTED = "#b5aa94"
BUTTON = "#40382a"


class GameGUI:
    def __init__(self, root, player, actions=None):
        self.root = root
        self.player = player
        # Each action callback receives the GUI object (self).
        self.actions = actions if actions is not None else {}
        self.stat_labels = {}
        self.meters = {}

        root.title("Adventure Academy: The Catacombs of Myrannar")
        root.geometry("1040x740")
        root.minsize(880, 650)
        root.configure(bg=BG)
        root.columnconfigure(1, weight=1)
        root.rowconfigure(1, weight=1)

        self.configure_styles()
        self.build_header()
        self.build_stats()
        self.build_adventure_log()
        self.build_controls()
        self.refresh_stats()
        self.write_log("Welcome, adventurer. Your journey into the catacombs awaits.")

    def configure_styles(self):
        style = ttk.Style(self.root)
        style.theme_use("clam")
        for name, color in [("Health", "#a85449"), ("Mana", "#507ba5"),
                            ("XP", "#a88b45")]:
            style.configure(name + ".Horizontal.TProgressbar", troughcolor=BG,
                            background=color, bordercolor=PANEL,
                            lightcolor=color, darkcolor=color, thickness=12)

    def heading(self, parent, text):
        return tk.Label(parent, text=text, bg=PANEL, fg=GOLD,
                        font=("Georgia", 12, "bold"), anchor="w")

    def build_header(self):
        header = tk.Frame(self.root, bg=BG)
        header.grid(row=0, column=0, columnspan=2, sticky="ew", padx=18, pady=(14, 8))
        tk.Label(header, text="ADVENTURE ACADEMY", bg=BG, fg=GOLD,
                 font=("Georgia", 11, "bold")).pack()
        tk.Label(header, text="The Catacombs of Myrannar", bg=BG, fg=TEXT,
                 font=("Georgia", 23, "bold")).pack()

    def build_stats(self):
        panel = tk.Frame(self.root, bg=PANEL, padx=16, pady=14, width=260)
        panel.grid(row=1, column=0, rowspan=2, sticky="nsew", padx=(18, 8), pady=(0, 18))
        panel.columnconfigure(0, weight=1)
        self.heading(panel, "CHARACTER SHEET").grid(row=0, column=0, columnspan=2, sticky="ew")
        self.name_label = tk.Label(panel, bg=PANEL, fg=TEXT, font=("Georgia", 17, "bold"), anchor="w", wraplength=220)
        self.name_label.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(12, 1))
        self.class_label = tk.Label(panel, bg=PANEL, fg=MUTED, font=("Arial", 11), anchor="w")
        self.class_label.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(0, 14))

        for row, (key, title, style) in enumerate([
            ("hp", "Health", "Health"), ("mana", "Mana", "Mana"), ("xp", "Experience", "XP")
        ]):
            line = 3 + row * 3
            tk.Label(panel, text=title, bg=PANEL, fg=TEXT, anchor="w").grid(row=line, column=0, sticky="w")
            value = tk.Label(panel, bg=PANEL, fg=TEXT, anchor="e")
            value.grid(row=line, column=1, sticky="e")
            bar = ttk.Progressbar(panel, maximum=1, value=0, style=style + ".Horizontal.TProgressbar", mode="determinate", length=218)
            bar.grid(row=line+1, column=0, columnspan=2, sticky="ew", pady=(3, 12))
            self.meters[key] = (value, bar)

        tk.Frame(panel, bg=BUTTON, height=1).grid(row=12, column=0, columnspan=2, sticky="ew", pady=(1, 10))
        for row, (key, title) in enumerate([
            ("attack", "Attack"), ("defense", "Defense / Dodge"),
            ("armor", "Armor"), ("gp", "Gold"), ("weapon", "Weapon"),
            ("skill", "Skill"), ("can_cast_spells", "Spellcasting")
        ], start=13):
            tk.Label(panel, text=title, bg=PANEL, fg=MUTED, anchor="w").grid(row=row, column=0, sticky="w", pady=4)
            label = tk.Label(panel, bg=PANEL, fg=TEXT, anchor="e", justify="right", wraplength=112)
            label.grid(row=row, column=1, sticky="e", padx=(8, 0), pady=4)
            self.stat_labels[key] = label

    def build_adventure_log(self):
        panel = tk.Frame(self.root, bg=PANEL, padx=14, pady=12)
        panel.grid(row=1, column=1, sticky="nsew", padx=(8, 18), pady=(0, 8))
        panel.columnconfigure(0, weight=1)
        panel.rowconfigure(2, weight=1)
        self.heading(panel, "ADVENTURE LOG").grid(row=0, column=0, sticky="w")
        self.location_label = tk.Label(panel, text="Location: Guild Entrance", bg=PANEL,
                                       fg=MUTED, font=("Arial", 10), anchor="w")
        self.location_label.grid(row=1, column=0, sticky="ew", pady=(5, 10))
        self.log = tk.Text(panel, bg=LOG_BG, fg=TEXT, relief="flat", bd=0, padx=12, pady=12,
                           font=("Arial", 11), wrap="word", state="disabled", height=9)
        self.log.grid(row=2, column=0, sticky="nsew")
        scrollbar = ttk.Scrollbar(panel, orient="vertical", command=self.log.yview)
        scrollbar.grid(row=2, column=1, sticky="ns")
        self.log.configure(yscrollcommand=scrollbar.set)

    def make_button(self, parent, title, action, row, column, color=BUTTON, **grid_options):
        button = tk.Button(parent, text=title, command=lambda: self.perform_action(action),
                           bg=color, fg=TEXT, activebackground=GOLD, activeforeground=BG,
                           disabledforeground=MUTED, relief="flat", bd=0, cursor="hand2",
                           font=("Arial", 11, "bold"), padx=10, pady=8)
        button.grid(row=row, column=column, sticky="ew", padx=3, pady=3, **grid_options)
        return button

    def build_controls(self):
        panel = tk.Frame(self.root, bg=PANEL, padx=12, pady=12)
        panel.grid(row=2, column=1, sticky="ew", padx=(8, 18), pady=(8, 18))
        panel.columnconfigure(1, weight=1)

        movement = tk.Frame(panel, bg=PANEL)
        movement.grid(row=0, column=0, sticky="n", padx=(0, 14))
        self.heading(movement, "MOVEMENT").grid(row=0, column=0, columnspan=3, sticky="w", pady=(0, 6))
        self.make_button(movement, "North", "north", 1, 1)
        self.make_button(movement, "West", "west", 2, 0)
        tk.Label(movement, text="+", fg=GOLD, bg=PANEL, font=("Georgia", 18)).grid(row=2, column=1)
        self.make_button(movement, "East", "east", 2, 2)
        self.make_button(movement, "South", "south", 3, 1)

        actions = tk.Frame(panel, bg=PANEL)
        actions.grid(row=0, column=1, sticky="nsew")
        actions.columnconfigure((0, 1), weight=1)
        self.heading(actions, "PLAYER ACTIONS").grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 6))
        self.make_button(actions, "Attack", "attack", 1, 0, "#683d35")
        self.cast_button = self.make_button(actions, "Cast Spell", "cast_spell", 1, 1, "#374d69")
        self.make_button(actions, "Use Item", "use_item", 2, 0)
        self.make_button(actions, "Backpack", "inventory", 2, 1)
        self.make_button(actions, "Search Room", "search", 3, 0)
        self.make_button(actions, "Run Away", "run_away", 3, 1)
        self.make_button(actions, "Equip Item", "equip_item", 4, 0, columnspan=2)

    @staticmethod
    def display_name(value):
        return str(getattr(value, "name", value)) if value is not None else "None"

    def refresh_stats(self):
        """Call after your game changes the Player object's attributes."""
        p = self.player
        self.name_label.config(text=getattr(p, "name", "") or "Unnamed Adventurer")
        archetype = self.display_name(getattr(p, "archtype", None))
        self.class_label.config(text=f"Level {getattr(p, 'level', 1)} | {archetype}")
        for key, maximum_key in [("hp", "max_hp"), ("mana", "max_mana"), ("xp", "next_level")]:
            current = getattr(p, key, 0)
            maximum = getattr(p, maximum_key, 0)
            label, bar = self.meters[key]
            label.config(text=f"{current} / {maximum}")
            bar.configure(maximum=max(1, maximum), value=max(0, min(current, maximum)))
        for key, label in self.stat_labels.items():
            value = getattr(p, key, None)
            if key == "can_cast_spells":
                value = "Yes" if value else "No"
            label.config(text=self.display_name(value))
        self.cast_button.config(state="normal" if getattr(p, "can_cast_spells", False) else "disabled")

    def write_log(self, message):
        self.log.configure(state="normal")
        self.log.insert("end", str(message) + "\n\n")
        self.log.see("end")
        self.log.configure(state="disabled")

    def set_location(self, name, description=None):
        self.location_label.config(text=f"Location: {name}")
        if description:
            self.write_log(description)

    def perform_action(self, action):
        """Route button clicks to your game logic and then update the display."""
        handler = self.actions.get(action)
        if handler is not None:
            message = handler(self)
            if message is not None:
                self.write_log(message)
        elif action == "inventory":
            self.show_inventory()
        elif action == "equip_item":
            self.show_equipment()
        else:
            self.write_log(f"{action.replace('_', ' ').title()} selected. Connect this action to your game logic.")
        self.refresh_stats()

    @staticmethod
    def is_weapon(item):
        # Match Weapon objects with the attributes used in inventory.py.
        return hasattr(item, "damage") and hasattr(item, "durability")

    def equip_weapon(self, item):
        """Swap the equipped weapon with a weapon in Player.items.

        The backpack holds unequipped items. For different inventory rules,
        supply an "equip_item" callback in the actions dictionary instead.
        """
        backpack = self.player.items
        index = next((i for i, obj in enumerate(backpack) if obj is item), None)
        if index is None or not self.is_weapon(item):
            return False
        previous = getattr(self.player, "weapon", None)
        backpack.pop(index)
        if previous is not None and previous is not item:
            if not any(obj is previous for obj in backpack):
                backpack.append(previous)
        self.player.weapon = item
        self.write_log(f"You equipped {self.display_name(item)}.")
        self.refresh_stats()
        return True

    def show_equipment(self):
        """Choose an available weapon to equip from the backpack."""
        popup = tk.Toplevel(self.root)
        popup.title("Equip Item")
        popup.geometry("420x360")
        popup.configure(bg=PANEL)
        popup.transient(self.root)
        self.heading(popup, "EQUIP ITEM").pack(anchor="w", padx=16, pady=(12, 4))
        tk.Label(popup, text=f"Current weapon: {self.display_name(getattr(self.player, 'weapon', None))}",
                 bg=PANEL, fg=MUTED, wraplength=380, justify="left").pack(anchor="w", padx=16, pady=(0, 10))
        weapons = [item for item in getattr(self.player, "items", [])
                   if self.is_weapon(item) and item is not getattr(self.player, "weapon", None)]
        listing = tk.Listbox(popup, bg=LOG_BG, fg=TEXT, relief="flat",
                             font=("Arial", 11), selectbackground=BUTTON,
                             exportselection=False)
        listing.pack(fill="both", expand=True, padx=16, pady=(0, 8))
        for item in weapons:
            listing.insert("end", f"{self.display_name(item)} | Damage: {item.damage}")
        status = tk.Label(popup, bg=PANEL, fg=MUTED, wraplength=380)
        status.pack(padx=16, pady=(0, 8))
        if not weapons:
            status.config(text="No unequipped weapons in your backpack.")
        else:
            status.config(text="Select a weapon to equip.")
            listing.selection_set(0)

        def confirm():
            selection = listing.curselection()
            if not selection:
                status.config(text="Select a weapon first.")
                return
            if self.equip_weapon(weapons[selection[0]]):
                popup.destroy()
            else:
                status.config(text="That weapon is no longer available.")

        buttons = tk.Frame(popup, bg=PANEL)
        buttons.pack(pady=(0, 12))
        tk.Button(buttons, text="Equip Selected", command=confirm, bg=BUTTON, fg=TEXT,
                  relief="flat", padx=14, pady=7,
                  state="normal" if weapons else "disabled").pack(side="left", padx=4)
        tk.Button(buttons, text="Cancel", command=popup.destroy, bg=BUTTON, fg=TEXT,
                  relief="flat", padx=14, pady=7).pack(side="left", padx=4)

    def show_inventory(self):
        """Display items from Player.items, without changing the inventory."""
        popup = tk.Toplevel(self.root)
        popup.title("Adventurer's Backpack")
        popup.geometry("380x340")
        popup.configure(bg=PANEL)
        popup.transient(self.root)
        self.heading(popup, "BACKPACK").pack(anchor="w", padx=16, pady=12)
        items = tk.Listbox(popup, bg=LOG_BG, fg=TEXT, relief="flat", font=("Arial", 11), selectbackground=BUTTON)
        items.pack(fill="both", expand=True, padx=16, pady=(0, 16))
        for item in getattr(self.player, "items", []):
            items.insert("end", self.display_name(item))
        if not items.size():
            items.insert("end", "Your backpack is empty.")
        tk.Button(popup, text="Close", command=popup.destroy, bg=BUTTON, fg=TEXT,
                  relief="flat", padx=18, pady=7).pack(pady=(0, 12))


# PREVIEW ONLY: Replace this sample player with your actual Player object in main.py.
if __name__ == "__main__":
    player = SimpleNamespace(
        name="Aldric", archtype="Wizard", level=1,
        hp=6, max_hp=6, mana=30, max_mana=30, xp=25, next_level=100,
        attack=1, defense=2, armor=2, gp=50,
        weapon=SimpleNamespace(name="Staff", damage=3, durability=10), skill="Enchant",
        can_cast_spells=True, items=["Healing Potion", "Torch", "Old Key",
                                     SimpleNamespace(name="Dagger", damage=4, durability=10)]
    )
    root = tk.Tk()
    gui = GameGUI(root, player)
    gui.set_location("Guild Entrance", "Four passages lead north, south, east and west. A pile of old rags lies near the southern exit.")
    root.mainloop()
