class Room:
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.visited = False
        self.exits = {}
        self.resources = {}

    def enter(self):
        if not self.visited:
            print(f"========== {self.name.upper()} ==========")
            print(f"{self.description}")
            self.visited = True
        else:
            print(f"You have returned to {self.name}")

    def connect(self, direction, room):
        self.exits[direction] = room

    def show_exits(self):
        if self.exits:
            for direction, room in self.exits.items():
                print(f"{direction} -> {room.name}")

        else:
            print(f"There is no available paths")

    def get_exit(self, direction):
        return self.exits.get(direction)

    def add_resource(self, name, quantity, weight):
        self.resources[name] = {
            "quantity": quantity,
            "max_quantity": quantity,
            "weight": weight
        }

    def show_resources(self):
        if self.resources:
           print("Available resources")
           for name, quantity in self.resources.items():
               print(f"{name}: {quantity['quantity']} ({quantity['weight']} kg each)")

        else:
            print("There are no resources in this room.")

    def gather_resource(self, name, quantity, inventory):

        if quantity <= 0:
            print("Invalid quantity")
            return False

        if name not in self.resources:
            print("This resource is not available in this room.")
            return False

        available_quantity = self.resources[name]["quantity"]
        resource_weight = self.resources[name]["weight"]
        total_weight = quantity * resource_weight
        remaining_capacity = inventory.capacity - inventory.get_total_weight()

        if quantity > available_quantity:
            print("Not enough resources available")
            return False
    
        if total_weight > remaining_capacity:
            print("Your inventory is too heavy!")
            return False

        if not inventory.add_item(name, resource_weight, quantity):
            return False

        self.resources[name]["quantity"] -= quantity

        if self.resources[name]["quantity"] == 0:
            del self.resources[name]
        
        print(f"You collected {quantity} {name}!")
        return True