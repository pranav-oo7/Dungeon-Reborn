class Creature:
    def __init__(self, name, species, health, attack, defense):
        self.name = name
        self.species = species
        self.health = health
        self.attack = attack
        self.defense = defense
        self.hunger = 30
        self.diet = []
        self.movement_chance = 0.3
        self.experience_reward = 30


    def eat(self, amount):
        self.hunger = max(self.hunger - amount, 0)

    def get_hungry(self, amount):
        self.hunger = min(self.hunger + amount, 100)

    def show_status(self):
        print(f"=========== CREATURE STATUS ==========")
        print(f"Name: {self.name}")
        print(f"Species: {self.species}")
        print(f"Health: {self.health}")
        print(f"Attack: {self.attack}")
        print(f"Defense: {self.defense}")
        print(f"Hunger: {self.hunger}")
        print("======================================")

    def take_damage(self, damage):
        damage_taken = max(damage - self.defense, 0)
        self.health -= damage_taken
        self.health = max(self.health, 0)

    def is_alive(self):
        if self.health > 0:
            return True
        else:
            return False

    def can_eat(self, food):
        return food in self.diet

    
    def feed(self, room, food, quantity):
        if not self.is_alive():
            print("A dead creature cannot eat!")
            return False

        if quantity <= 0:
            print("Invalid quantity!")
            return False

        if not self.can_eat(food):
            print("This creature cannot eat this food!")
            return False
        
        if food not in room.resources:
            print("This food is not available in this room!")
            return False
        
        available_quantity = room.resources[food]["quantity"]
        
        if quantity > available_quantity:
            print("There is not enough quantity!")
            return False
        
        hunger_reduction = quantity * 20
        
        room.resources[food]["quantity"] -= quantity
        
        if room.resources[food]["quantity"] == 0:
            del room.resources[food]

        self.eat(hunger_reduction)
        
        print(f"{self.name} ate {quantity} {food}!")
        return True

    def hunt(self, prey):
        if not self.is_alive():
            print("A dead creature cannot hunt!")
            return False
        
        if not self.can_eat(prey.species):
            print("This creature cannot hunt this prey!")
            return False
            
        if not prey.is_alive():
            print("This creature is dead!")
            return False
    
        prey.take_damage(self.attack)
    
        if prey.is_alive():
            print(f"{prey.name} survived the attack!") 
            return False    
            
        print(f"{self.name} successfully hunted {prey.name}!")
        self.eat(40)
        return True


class Herbivore(Creature):
    def __init__(self, name, health, attack, defense):
        super().__init__(name, "Herbivore", health, attack, defense)
        self.diet = ["Glowing Mushroom", "Underground Plant"]
        self.movement_chance = 0.2
        self.experience_reward = 20
        

class Predator(Creature):
    def __init__(self, name, health, attack, defense):
        super().__init__(name, "Predator", health, attack, defense)
        self.diet = ["Herbivore"]
        self.movement_chance = 0.4
        self.experience_reward = 50
    
class Omnivore(Creature):
    def __init__(self, name, health, attack, defense):
        super().__init__(name, "Omnivore", health, attack, defense)
        self.diet = [
            "Glowing Mushroom",
            "Underground Plant",
            "Herbivore"
        ]
        self.movement_chance = 0.3
        self.experience_reward = 35

            

