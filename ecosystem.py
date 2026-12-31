import random
from creature import Herbivore, Predator, Omnivore

class Ecosystem:
    def __init__(self, dungeon):
        self.dungeon = dungeon
        self.populations = {}
        self.turn = 0

    def add_creature(self, room, creature):
        if room not in self.populations:
            self.populations[room] = []

        self.populations[room].append(creature)

    def get_creatures(self, room):
        return self.populations.get(room, [])

    def show_creatures(self, room):
        creatures = self.get_creatures(room)
        if not creatures:
            print("No creatures are present")

        else:
            for creature in creatures:
                print(f"{creature.name} - {creature.species}")


    def remove_creature(self, room, creature):
        if room not in self.populations:
            return False

        if creature not in self.populations[room]:
            return False

        self.populations[room].remove(creature)
        return True

    def move_creature(self, creature, from_room, to_room):
        if creature not in self.get_creatures(from_room):
            return False
        
        if not creature.is_alive():
            return False

        if to_room not in from_room.exits.values():
            return False

        self.remove_creature(from_room, creature)
        self.add_creature(to_room, creature)
        return True

    def move_creatures(self):
        for room in list(self.populations.keys()):
            creatures = self.populations[room].copy()

            for creature in creatures:
                if not creature.is_alive():
                    continue

                if random.random() < creature.movement_chance:
                    if room.exits:
                        destination = random.choice(list(room.exits.values()))
                        self.move_creature(creature, room, destination)

    def regenerate_resources(self):
        for room in self.dungeon.rooms.values():
            for resource in room.resources.values():
                if resource["quantity"] < resource["max_quantity"]:
                    resource["quantity"] += 1


    def advance_turn(self):
        self.turn += 1
        for room in self.populations:
            for creature in self.populations[room]:
                if creature.is_alive():
                    creature.get_hungry(10)

        self.feed_creatures()
        self.hunt_creatures()
        self.move_creatures()
        self.regenerate_resources()

        for room in self.populations:
            for creature in self.populations[room]:
                if creature.is_alive() and creature.hunger >= 100:
                    creature.take_damage(10)

        self.remove_dead_creatures()
       
        print(f"Ecosystem turn: {self.turn}")


    def feed_creatures(self):
        for room in self.populations:
            for creature in self.populations[room]:
                if creature.is_alive():
                    for food in room.resources:
                        if creature.can_eat(food):
                            creature.feed(room, food, 1)
                            break

    def hunt_creatures(self):
        for room in self.populations:
            creatures = self.populations[room].copy()

            for predator in creatures:
                if not predator.is_alive():
                    continue

                if predator.hunger < 70:
                    continue

                for prey in creatures:
                    if prey is predator:
                        continue

                    if prey.species in predator.diet and prey.is_alive():
                        if predator.hunt(prey):
                            self.remove_creature(room, prey)
                            break

    def remove_dead_creatures(self):
        for room in self.populations:
            living_creatures = [
                creature for creature in self.populations[room]
                if creature.is_alive()
            ]
            self.populations[room] = living_creatures
    
    def populate_dungeon(self):
        entrance = self.dungeon.rooms["Entrance Chamber"]
        mossy = self.dungeon.rooms["Mossy Passage"]
        flooded = self.dungeon.rooms["Flooded Chamber"]
        #Entrance Chamber
        glowhorn1 = Herbivore("Glowhorn", 40, 5, 2)
        glowhorn2 = Herbivore("Silverback", 45, 6, 3)
        #Mossy Passage
        cave_stalker = Predator("Cave Stalker", 80, 15, 3)
        mossback = Omnivore("Mossback", 60, 10, 4)
        #Flooded Chamber
        cave_rat = Herbivore("Cave Rat", 30, 4, 1)

        self.add_creature(entrance, glowhorn1)
        self.add_creature(entrance, glowhorn2)

        self.add_creature(mossy, cave_stalker)
        self.add_creature(mossy, mossback)

        self.add_creature(flooded, cave_rat)

        # Entrance Chamber resources
        entrance.add_resource("Glowing Mushroom", 8, 0.2)
        # Mossy Passage resources
        mossy.add_resource("Underground Plant", 6, 0.5)
        # Flooded Chamber resources
        flooded.add_resource("Glowing Mushroom", 5, 0.2)