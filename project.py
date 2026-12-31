from inventory import Inventory
from dungeon import Dungeon
from ecosystem import Ecosystem

class Player:
    def __init__(self, name):
        self.name = name
        self.health = 100
        self.max_health = 100
        self.stamina = 100
        self.max_stamina = 100
        self.attack = 10
        self.defense = 5
        self.level = 1
        self.experience = 0
        self.inventory = Inventory()

    def take_damage(self, damage):
        damage_taken = max(damage - self.defense, 0)
        self.health = max(self.health - damage_taken, 0)

    def heal(self, amt):
        self.health = min(self.health + amt, self.max_health)

    def rest(self):
        self.stamina = min(self.stamina + 30, self.max_stamina)

    def use_stamina(self, amount):
        if self.stamina >= amount:
            self.stamina -= amount
            return True
        else:
            print("You are exhausted!")
            return False

    def gain_experience(self, exp):
        self.experience += exp
        required_exp = 100 + (self.level - 1) * 50
        while self.experience >= required_exp:
            self.level_up()
            self.experience -= required_exp
            required_exp = 100 + (self.level - 1) * 50

    def level_up(self):
        self.level += 1
        self.max_health += 10
        self.health = min(self.health + 10, self.max_health)
        self.max_stamina += 5
        self.stamina = min(self.stamina + 5, self.max_stamina)
        self.attack += 2
        self.defense += 1

    def show_status(self):
        print(f"Player: {self.name}")
        print(f"Level: {self.level}")
        print(f"Health: {self.health}/{self.max_health}")
        print(f"Stamina: {self.stamina}/{self.max_stamina}")
        print(f"Attack: {self.attack}")
        print(f"Defense: {self.defense}")
        print(f"Experience: {self.experience}")

    def use_item(self, name):
        return self.inventory.use_item(name, self)


def get_player_name():
    while True:
        player_name = input("\nEnter your name: ").strip()

        if player_name:
            return player_name

        print("Your name cannot be nothing. Try again!")


def show_main_menu():
    print("\n========== MAIN MENU ==========")
    print("1. Begin Adventure")
    print("2. Game Info")
    print("3. Exit Game")

    while True:
        choice = input("\nChoose your option: ").strip()

        if choice in ("1", "2", "3"):
            return choice

        print("Sorry! Please choose 1, 2, or 3.")


def show_adventure_menu():
    print("\n========== ADVENTURE MENU ==========")
    print("1. Explore Dungeon")
    print("2. Open Inventory")
    print("3. View Player Status")
    print("4. Return to Main Menu")

    while True:
        adventure_choice = input("\nChoose what you want!: ").strip()

        if adventure_choice in ("1", "2", "3", "4"):
            return adventure_choice

        print("This is not good adventurer, You should choose from the four!")
    


def main():
    print("==========DUNGEON REBORN==========")
    print("========THE LIVING DEPTHS==========")

    print("\nWelcome, adventurer!")

    player_name = get_player_name()
    player = Player(player_name)
    dungeon = Dungeon()
    ecosystem = Ecosystem(dungeon)
    ecosystem.populate_dungeon()

    player.inventory.add_item(name = "Health Potion", 
                            weight = 0.5, 
                            quantity = 2, 
                            item_type = "healing", 
                            effect = 30
                            )
                
    player.inventory.add_item(name = "Energy Food", 
                            weight = 0.3, 
                            quantity = 2,
                            item_type = "stamina", 
                            effect = 25
                            )
    
    player.inventory.show_inventory()

    print(f"\nWelcome to the depths, {player_name}!")

    while True:
        choice = show_main_menu()

        if choice == "1":
            print(f"\nYour adventure begins, {player_name}!")

            while True:
                adventure_choice = show_adventure_menu()

                if adventure_choice == "1":
                    result = dungeon.explore(ecosystem, player)

                    if result == "defeat":
                        print("\nYour journey has ended")
                        return

                elif adventure_choice == "2":
                    player.inventory.show_inventory()

                elif adventure_choice == "4":
                    break

                elif adventure_choice == "3":
                    player.show_status()

        elif choice == "2":
            print("\nExplore the mysteries of the Living Depths.")
            print("Survive, explore, and maintain the balance of the ecosystem.")

          
        elif choice == "3":
            print(f"\nGoodbye, {player_name}!")
            break

if __name__ == "__main__":
    main()