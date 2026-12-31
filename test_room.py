
import unittest

from room import Room
from inventory import Inventory


class TestRoom(unittest.TestCase):

    def setUp(self):
        self.room = Room("Test Chamber", "A dark room.")
        self.inventory = Inventory()

    def test_room_creation(self):
        self.assertEqual(self.room.name, "Test Chamber")
        self.assertFalse(self.room.visited)

    def test_connect_rooms(self):
        other_room = Room("Mossy Passage", "A moss-covered passage.")

        self.room.connect("North", other_room)

        self.assertIs(self.room.get_exit("North"), other_room)

    def test_add_resource(self):
        self.room.add_resource("Mushroom", 5, 0.2)

        self.assertEqual(
            self.room.resources["Mushroom"]["quantity"], 5
        )

    def test_gather_resource(self):
        self.room.add_resource("Mushroom", 5, 0.2)

        self.room.gather_resource("Mushroom", 2, self.inventory)

        self.assertEqual(
            self.room.resources["Mushroom"]["quantity"], 3
        )
        self.assertEqual(
            self.inventory.items["Mushroom"]["quantity"], 2
        )


if __name__ == "__main__":
    unittest.main()
