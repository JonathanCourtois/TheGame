from src.Object.character import Character, INVENTORY_SIZE
from src.Object.item import Item
from src.Object.equipment import Equipment
import src.utils.random_generator as randgen
from src.utils.display import ctxt, Colors, dprint, ask_int, console
import random
from rich import box
from rich.table import Table

class Merchant(Character):
    def __init__(self) -> None:
        """
        Initialize the Merchant class.
        """
        super().__init__()
        # from Character :
        # self.inventory = []
        # self.equipment = {'head': None, 'body': None, 'legs': None, 'feet': None, 'left hand': None, 'right hand': None, 'neck': None, 'ring1': None, 'ring2': None, 'belt': None}
        self.name = "Merchant"
        self.customer = None
        self.store = None

    def trade(self, customer):
        self.customer = customer
        console.print(f"{self.name}:\n\t{self.customer.displayed_name()}, Welcome to my store!\n")
        self.dialogue()
        return

    def generate(self, customer):
        """
        Generate a random store for the merchant.
        """
        self.customer = customer
        lvl_modifier = random.randint(-6, 1)
        level = int(self.customer.level+lvl_modifier)if int(self.customer.level+lvl_modifier)< self.maxlevel else self.maxlevel
        level = int(level if level > 0 else 1)
        super().generate(level=level)
        store = []
        number_of_item = random.randint(1, 10)
        for i in range(number_of_item):
            
            local_lvl_modifier = random.randint(-4, 2)
            local_lvl_modifier = max(1, self.level+local_lvl_modifier)
            local_lvl_modifier = min(self.maxlevel, local_lvl_modifier)
            if random.randint(0, 1) == 1:
                store.append(Item.generate_random_item(level=local_lvl_modifier))
            else:
                store.append(Equipment.generate_random_equipment(level=local_lvl_modifier))
        self.store = store
        return self
    
    def display_store(self):
        """
        Display the name and price of the items in the store.
        """
        table = Table(box=box.SIMPLE_HEAD, title=f"{self.name}'s lvl {self.level} Store")
        table.add_column("ID", justify="right")
        table.add_column("Item")
        table.add_column("Lvl", justify="right")
        table.add_column("Rarity")
        table.add_column("Price", justify="right")
        for i, item in enumerate(self.store):
            affordable = self.customer.gold >= item.gold
            price_style = "gold" if affordable else "error"
            table.add_row(
                str(i),
                item.displayed_name(),
                str(item.level),
                f"[rarity.{item.rarity.name}]{item.rarity.name}[/]",
                f"[{price_style}]{item.gold}[/] gold",
            )
        console.print(table)

    def dialogue(self):
        """
        Display the merchant's dialogue.
        """
        while True:
            self.display_store()

            console.print(f"\nYour gold: {ctxt(f'{self.customer.gold}', Colors.YELLOW)}")
            console.print(f"Your inventory items : {len(self.customer.inventory)}/{INVENTORY_SIZE}\n")

            action = console.input("What would you like to do? (b: buy, s: sell, e: exit) ").lower()
            if action == 'b':
                self.buy_item()
            elif action == 's':
                self.sell_item()
            elif action == 'e':
                console.print("Goodbye!")
                return
            else:
                console.print("Action not recognized. Please try again.")
        
    def buy_item(self):
        """
        Buy an item from the store.
        """
        if len(self.store) <= 0:
            console.print(f"The Merchant as {ctxt('nothing',Colors.RED)} to sell.")
            return
        
        item_index = ask_int("Enter the index of the item you want to buy: ", 0, len(self.store)-1)
        item = self.store[item_index]
        if self.customer.gold > item.gold:
            if len(self.customer.inventory) >= INVENTORY_SIZE:
                console.print(f"{ctxt("You can't carry more than 4 items.",Colors.RED)}")
            else:
                console.print(f"\nYou bought {item.displayed_name()} for {ctxt(f'{item.gold}',Colors.YELLOW)} gold.\n")
                # Add the item to the character's inventory
                self.customer.inventory.append(item)
                # character.inventory.append(item)
                # Remove the item from the store
                self.store.pop(item_index)
                self.customer.gold -= item.gold
                console.print(f"You have {ctxt(f'{self.customer.gold}',Colors.YELLOW)} gold left.\n")
        else:
            console.print("You don't have enough gold.")

        return
    
    def sell_item(self):
        """
        sell an item from the character inventory.
        """
        if len(self.customer.inventory) <= 0:
            console.print(f"You have {ctxt('nothing',Colors.RED)} to sell.")
            return
        
        console.print("Inventory:\n")
        console.print(self.customer.display_inventory())
        item_index = ask_int("Enter the index of the item you want to sell: ", 0, len(self.customer.inventory)-1)
        item = self.customer.inventory[item_index]
        
        self.customer.remove_from_inventory(item)
        console.print(f"\n{item.displayed_name()} has been sell from your inventory for {ctxt(f'{item.gold}',Colors.YELLOW)} gold.")
        self.customer.gold += item.gold
        console.print(f"You have {ctxt(f'{self.customer.gold}',Colors.YELLOW)} gold left.")

        return
