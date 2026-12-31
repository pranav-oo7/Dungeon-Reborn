class Inventory:
    def __init__(self, capacity = 20):
        self.capacity = capacity
        self.items = {}


    def add_item(self, name, weight, quantity = 1, item_type = None, effect = 0):
        new_item_weight = weight * quantity
        current_weight = self.get_total_weight()

        if current_weight + new_item_weight > self.capacity:
            return False

        if name in self.items:
             self.items[name]["quantity"] += quantity
        else:
            self.items[name] = {
                "weight": weight,
                "quantity": quantity,
                "type": item_type,
                "effect": effect
            }

        return True


    def get_total_weight(self):
        total_weight = 0

        for i in self.items:
            item_weight = self.items[i]["weight"] * self.items[i]["quantity"]
            total_weight = total_weight + item_weight
        return total_weight


    def remove_item(self, name, quantity = 1):
        if name not in self.items:
            return False
        available_quantity = self.items[name]["quantity"]

        if quantity > available_quantity or quantity <= 0:
            return False

        if quantity == available_quantity:
            del self.items[name]
        else:
            self.items[name]["quantity"] -= quantity

        return True


    def show_inventory(self):
        print("========== INVENTORY ==========")

        if not self.items:
            print("Your inventory is empty!")
            return

        print(f"\nCarrying weight: {self.get_total_weight()} / {self.capacity} kg")

        for name in self.items:
            quantity = self.items[name]["quantity"]
            item_weight = self.items[name]["weight"] * quantity

            print(f"{name}     x{quantity}     {item_weight} kg")

        print(f"\nRemaining capacity: {self.capacity - self.get_total_weight()} kg")
        

    def use_item(self, name, player):
        if name not in self.items:
            return False

        item_type = self.items[name]["type"]
        effect = self.items[name]["effect"]

        if item_type == "healing":
            if player.health < player.max_health:
                player.heal(effect)
                self.remove_item(name)
                return True
            else:
                return False

        elif item_type == "stamina":
            if player.stamina < player.max_stamina:
                player.stamina = min(player.stamina + effect, player.max_stamina)
                self.remove_item(name)
                return True
            else:
                return False

        else:
            return False