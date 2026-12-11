# -*- coding: utf-8 -*-
import random
from src.utils.random_generator import random_rarity, Rarity, roll_d
from src.utils.display import color_text_from_rarity, ctxt, Colors, dprint, fside, console
from rich import box
from rich.console import Group
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

class Entity:
    def __init__(self):
        self.name = "Entity"
        self.rarity         = Rarity.D

        self.constitution   = 1 # for defense
        self.strength       = 1 # for attack
        self.focus          = 1 # for critical hit
        self.speed          = 1 # for speed
        self.life           = 10
        self.maxlife        = 10

        self.level          = 1
        self.maxlevel       = 25  

        self.cr             = self.calculate_cr()
        self.gold           = 0
        self.xp             = 0

    def display_stats(self, cr:bool=True, life:bool=True, cst:bool=True, spd:bool=True, strg:bool=True, fcs:bool=True,
                      gold:bool=False, xp:bool=False):
        """
        Display the stats of the entity.
        """
        
        stats = f"Name : {color_text_from_rarity(f'{self.name:^20s}', self.rarity)} : "
        stats = f"{stats}Class {color_text_from_rarity(self.rarity.name, self.rarity)}\n"
        stats = f"{stats}Level {'-'*21} :{' '*3}{self.level:2d}\n"
        if cr:
            stats = f"{stats}CR {'-'*24} :{' '*2}{self.cr:3d}\n"
        if life:
            stats = f"{stats}Life {'-'*22} :{' '*2}{ctxt(f'{self.life:3d}',Colors.GREEN)}/{ctxt(f'{self.maxlife:<3d}',Colors.GREEN)}\n"
        if cst:
            stats = f"{stats}Constitution {'-'*14} :{' '*3}{self.constitution:2d}\n"
        if spd:
            stats = f"{stats}Speed {'-'*21} :{' '*3}{self.speed:2d}\n"
        if strg:
            stats = f"{stats}Strength {'-'*18} :{' '*3}{self.strength:2d}\n"
        if fcs:
            stats = f"{stats}Focus {'-'*21} :{' '*3}{self.focus:2d}\n"
        if gold:
            stats = f"{stats}Gold {'-'*22} :{' '*1}{ctxt(f'{self.gold:4d}',Colors.YELLOW)}\n"
        if xp:
            stats = f"{stats}XP {'-'*24} :{' '*2}{ctxt(f'{self.xp:3d}',Colors.CYAN)}/{ctxt(f'{(4*self.level)**2:<3d}',Colors.CYAN)}\n"
        return stats

    def get_equipment_name(self, slot):
        """
        Get the name of the equipment in the given slot.
        Return E Error because Entity has no equipment.
        """
        return "E Error"

    def get_inventory_item_name(self, index):
        """
        Get the name of the item in the inventory at the given index.
        Return E Error because Entity has no inventory.
        """
        return "E Error"

    def display_sheet(self, equipment=False, inventory=False, xp=False):
        """
        Build the entity sheet as a Rich renderable: a Panel (title = rarity-colored
        name + class) containing the stats table, and optionally the equipment grid
        and the inventory grid. Width adapts to the terminal automatically.
        """
        rarity = f"rarity.{self.rarity.name}"
        title = Text.assemble((self.name, rarity), (f"  Class {self.rarity.name}", rarity))

        stats = Table(box=None, show_header=False, pad_edge=False, padding=(0, 1))
        stats.add_column("stat", style="bold", no_wrap=True)
        stats.add_column("value", justify="right")
        stats.add_row("Level", str(self.level))
        stats.add_row("CR", str(self.cr))
        stats.add_row("Life", f"[{self.life_color()}]{self.life}[/]/{self.maxlife}")
        stats.add_row("Constitution", str(self.constitution))
        stats.add_row("Speed", str(self.speed))
        stats.add_row("Strength", str(self.strength))
        stats.add_row("Focus", str(self.focus))
        stats.add_row("Gold", f"[gold]{self.gold}[/]")
        if xp:
            stats.add_row("XP", f"[xp]{self.xp}[/]/{(4 * self.level) ** 2}")

        parts = []
        if equipment:
            eq = Table(box=box.ROUNDED, title="Equipment", show_header=False, pad_edge=False, padding=(0, 1))
            eq.add_column("slot", style="bold")
            eq.add_column("item")
            for slot in ['head', 'neck', 'left hand', 'body', 'right hand', 'belt',
                         'legs', 'ring1', 'feet', 'ring2']:
                name = self.get_equipment_name(slot)
                eq.add_row(slot, name if name not in ("----", "E Error") else "[dim]empty[/]")
            grid = Table.grid(padding=(0, 2))
            grid.add_column()
            grid.add_column()
            grid.add_row(stats, eq)
            parts.append(grid)
        else:
            parts.append(stats)

        if inventory:
            inv = Table(box=box.SQUARE, title="Inventory", show_header=False, pad_edge=False)
            inv.add_column()
            inv.add_column()
            for row in range(2):
                cells = []
                for col in range(2):
                    name = self.get_inventory_item_name(row * 2 + col)
                    cells.append(name if name != 'Empty' else "[dim]Empty[/]")
                inv.add_row(*cells)
            parts.append(inv)

        return Panel(Group(*parts), title=title, border_style="blue", padding=(1, 2))

    def calculate_cr(self):
        """
        Calculate the Challenge Rating (CR) of the entity.
        CR is calculated as the sum of the average competence rolls and the life.
        """
        return int((self.constitution + self.strength + self.focus + self.level + self.speed + self.maxlife/10) / 6)
    
    def displayed_name(self):
        """
        Returns the name of the entity.
        """
        return color_text_from_rarity(f'{self.name}', self.rarity)

    def attack(self, combat_log: str = "", log_side: str = 'None'):
        """
        Roll attack stats.
        Returns a tuple of hit and damage.
        """
        hit         = roll_d(self.speed)
        crit        = True if roll_d(100) <= self.focus else False
        damage      = 0
        if hit > 0:
            damage  = roll_d(self.strength)
            if crit:
                damage  += roll_d(self.strength)
                crit_log = f"{ctxt('CRIT Hit!',Colors.RED)}"
            else:
                crit_log = f"{ctxt('Hit.',Colors.RED)}"
                
            # combat_log += f"{self.displayed_name()} made {ctxt(f'{hit:3d}',Colors.RED)} to {damage_log}" 
            formated_log = f"Made {ctxt(f'{hit:3d}',Colors.RED)} to {crit_log}"

            combat_log += fside(formated_log, side=log_side)+"\n"

        return hit, damage, combat_log
    
    def defend(self, hit, damage, combat_log="", log_side: str = 'None'):
        """
        Roll the defence against an attack.
        If the hit is greater than the CA, reduce life by damage.
        """
        const_check = roll_d(self.constitution)
        combat_log  = combat_log
        damage_log  = ""
        life_log    = ""
        
        if hit == 0:
            # combat_log  = ""
            return combat_log
        
        elif hit >= const_check:
            self.life   -= damage
            damage_log  = f"takes {ctxt(f'{damage:2d}',Colors.RED)} damage!"
            life_log    = self.life_status()

        # proba_display = random.random()
        if hit < const_check/2 : # and proba_display < 0.5:
            damage_log = f"dodges the attack!"
        elif hit < const_check : # proba_display < 0.5:
            damage_log = f"blocks the attack!"
        
        combat_log += f"{fside(damage_log, side=log_side)}\n"
        combat_log += f"{fside(life_log, side=log_side)}\n"
        # else:
        #     combat_log  = ""
        
        return combat_log

    def life_color(self):
        """
        Returns the Rich style of the life bar based on the current life.
        """
        if self.life < self.maxlife*0.2:
            return "life.critical"
        elif self.life < self.maxlife*0.5:
            return "life.low"
        else:
            return "life"

    def life_bar(self, width=20):
        """Markup string of a life bar, colored by the current life ratio."""
        ratio = max(0.0, min(1.0, self.life / self.maxlife)) if self.maxlife else 0.0
        filled = int(ratio * width)
        return ctxt("\u2588" * filled + "\u2591" * (width - filled), self.life_color())

    def life_status(self, add_name=False):
        """
        Returns a sentence relating the life status of the entity.
        """
        if add_name:
            name = f"{self.displayed_name()} "
        else:
            name = ""
        if self.life <= 0:
            return f"{name}is dead!"
        elif self.life < self.maxlife*0.2:
            return f"{name}looks really bad!"
        elif self.life < self.maxlife*0.5:
            return f"{name}looks wounded!"
        else:
            return f"{name}looks to handle it!"

    def heal(self, amount):
        """
        Heal the entity by a certain amount.
        If the healed life exceeds max life, set it to max life.
        """
        self.life += amount
        if self.life > self.maxlife:
            self.life = self.maxlife
        console.print(f"{self.displayed_name()} heals and{self.life_status()}")

    def rename(self, name):
        """
        Rename the entity.
        """
        rename_display = f"{self.displayed_name()} has been renamed to "
        self.name = name
        rename_display += f"{self.displayed_name()} !"
        console.print(rename_display)

    def Check_level(self, randomize=False, debug=False):
        """
        Check the xp and set the level of the entity
        Give one credit to upgrade stats per level until max level.
        """
        credits = 0
        while self.xp >= (4*self.level)**2: # Level up condition
            self.xp -=  (4*self.level)**2
            if self.level >= self.maxlevel:
                console.print(f"{self.displayed_name()} is already at max level!")
                return
            self.level += 1
            credits += 1
        if credits > 0 :
            console.print(f"{self.displayed_name()} leveled up! New level: {self.level}")
            self.upgrade_stats(credit=credits, randomize=randomize, debug=debug)

        return 
    
    def gain_xp(self, xp, randomize=False, debug=False):
        """
        Gain xp and check if the entity levels up.
        """
        self.xp += xp
        console.print(f"{self.displayed_name()} gained {xp} XP!")
        self.Check_level(randomize=randomize, debug=debug)

    def upgrade_stats(self, credit=1, randomize=False, debug=False):
        """
        Upgrade the entity's stats.
        Allows the entity to upgrade n stats randomly.
        """
        stat_names = {1: "constitution", 2: "strength", 3: "focus", 4: "speed", 5: "maxlife"}
        stats = {1: f"constitution\t{self.constitution:3d} -> {self.constitution+1:3d}\tChance to block an attack.", 
                 2: f"strength\t\t{self.strength:3d} -> {self.strength+1:3d}\tDeal damage when hit.", 
                 3: f"focus\t\t{self.focus:3d} -> {self.focus+1:3d}\tChance of critical damage if hit.", 
                 4: f"speed\t\t{self.speed:3d} -> {self.speed+1:3d}\tChance to hit and initiative per turn.", 
                 5: f"maxlife\t\t{self.maxlife:3d} -> {self.maxlife+10:3d}\tMaximum life."}
        while credit > 0:
            if randomize:
                action = random.randint(1, 5)
                if debug:
                    console.print(f"{self.displayed_name()} randomly chose to upgrade {stats[action]}!")
            else:
                console.print(self.display_sheet(equipment=True, inventory=True, xp=True))
                console.print(f"{self.displayed_name()} has {credit} upgrade credits left.")
                console.print("Available stats to upgrade:")
                for i, stat in stats.items():
                    console.print(f"{i} - {stat}")
                action = console.input("Enter the number of the stat you want to upgrade: ")
                try:
                    action = int(action)
                    if action < 1 or action > 5:
                        console.print("Invalid input. Please enter a number between 1 and 5.")
                        continue
                except ValueError:
                    console.print("Invalid input. Please enter a number.")
                    continue
            if action == 1:
                self.constitution += 1
            elif action == 2:
                self.strength += 1
            elif action == 3:
                self.focus += 1
            elif action == 4:
                self.speed += 1
            elif action == 5:
                self.maxlife    += 10
                self.life       += 10
            credit -= 1
            if debug:
                console.print(f"{self.displayed_name()} upgraded {stat_names[action]} to {getattr(self, stat_names[action])}!")
        self.cr = self.calculate_cr()
        if debug:
            console.print(f"{self.displayed_name()} CR is now {self.cr}!")
            console.print(self.display_stats(xp=True))

    def generate(self, level:int = None, rarity:Rarity = None):
        """
        Generates a random entity with a random rarity and stats.
        """
        if rarity is None: # Set rarity to random value
            self.rarity = random_rarity()
        else:
            self.rarity = rarity
        # Add credits upgrade from rarity
        rarity_credit = (self.rarity.value)*5

        if level is None: # Set level to random value
            self.level = random.randint(1, self.maxlevel)
        else:
            self.level = min(level, self.maxlevel)
        # Add credits upgrade from level
        level_credit = self.level-1

        total_credit = rarity_credit + level_credit
        # Upgrade stats
        self.upgrade_stats(credit=total_credit, randomize=True, debug=False)
        return self

if __name__ == "__main__":
    entity = Entity()
    console.print(entity.display_stats())
    entity.attack()
    entity.defend(5, 3)
    entity.heal(5)
    entity.rename("NewName")
    entity.gain_xp(10)
    entity.upgrade_stats(credit=2, debug=True)
    for i in range(10):
        rentity = Entity().generate()
        rentity.rename("RandomEntity")
        console.print(rentity.display_stats())
    
    rentity = Entity().generate(level=25)
    rentity.xp = 10000
    for i in range(2**3):
        a,b,x = bin(i)[2:].zfill(3)
        console.print(rentity.display_sheet(inventory=bool(int(a)), equipment=bool(int(b)), xp=bool(int(x))))
    rentity.display_sheet(equipment=True, inventory=True, xp=True)
        
