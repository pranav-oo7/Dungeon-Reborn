from room import Room
from combat import start_combat

class Dungeon:
    def __init__(self):
        
        entrance = Room(
            "Entrance Chamber",
            "A cold, ancient chamber. Strange markings cover the walls."
        )

        mossy_passage = Room(
            "Mossy Passage",
            "A narrow passage covered in glowing green moss"
        )

        flooded_chamber = Room(
            "Flooded Chamber",
            "Dark water fills this chamber. Something moves beneath the surface."
        )

        self.rooms = {
            "Entrance Chamber": entrance,
            "Mossy Passage": mossy_passage,
            "Flooded Chamber": flooded_chamber
        }

        entrance.connect("North", mossy_passage)
        mossy_passage.connect("South", entrance)
        entrance.connect("East", flooded_chamber)
        flooded_chamber.connect("West", entrance)

        self.starting_room = self.rooms["Entrance Chamber"]

    def move(self, current_room, direction):
        destination = current_room.get_exit(direction)

        if destination is None:
            print("There is no path in that direction!")
            return None

        return destination

    def explore(self, ecosystem, player):
        current_room = self.starting_room
        while True:
            current_room.enter()
            ecosystem.show_creatures(current_room)
            current_room.show_resources()
            current_room.show_exits()
            creatures = ecosystem.get_creatures(current_room)

            action = input(
                "\nEnter direction, 'gather', 'fight' or 'quit':"
            ).strip().title()

            if action == "Quit":
                print("Leaving the dungeon....")
                break

            elif action == "Gather":
                if not current_room.resources:
                    print("There are no resources to gather")
                    continue

                resource_name = input("Which resource do you want to gather? ").strip().title()

                try:
                    quantity = int(input("How many do you want to gather? "))
                except ValueError:
                    print("Please enter a valid number")
                    continue

                current_room.gather_resource(
                    resource_name,
                    quantity,
                    player.inventory
                )

            elif action == "Fight":
                creatures = ecosystem.get_creatures(current_room)
                
                if not creatures:
                    print("There are no creatures to fight here")
                    continue

                print("\nChoose a creature to fight: ")

                for index, creature in enumerate(creatures, start = 1):
                    print(f"{index}. {creature.name} ({creature.health} HP)")

                try:
                    choice = int(input("Choose creature number: "))
                except ValueError:
                    print("Please enter a valid number")
                    continue
                if choice < 1 or choice > len(creatures):
                    print("Invalid creature selection. Not applicable")
                    continue

                enemy = creatures[choice - 1]

                result = start_combat(player, enemy, ecosystem, current_room)

                if result == "defeat":
                    print("\n========== GAME OVER ==========")
                    print("You have fallen in the depths")
                    return "defeat"

            else:
                destination = self.move(current_room, action)

                if destination is not None:
                    current_room = destination
                    ecosystem.advance_turn()

        return "quit"
                    