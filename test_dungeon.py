
import unittest

from dungeon import Dungeon


class TestDungeon(unittest.TestCase):

    def setUp(self):
        self.dungeon = Dungeon()

    def test_starting_room(self):
        self.assertEqual(
            self.dungeon.starting_room.name,
            "Entrance Chamber"
        )

    def test_room_connections(self):
        entrance = self.dungeon.rooms["Entrance Chamber"]
        mossy = self.dungeon.rooms["Mossy Passage"]
        flooded = self.dungeon.rooms["Flooded Chamber"]

        self.assertIs(entrance.get_exit("North"), mossy)
        self.assertIs(entrance.get_exit("East"), flooded)

        self.assertIs(mossy.get_exit("South"), entrance)
        self.assertIs(flooded.get_exit("West"), entrance)

    def test_invalid_direction(self):
        entrance = self.dungeon.starting_room

        result = self.dungeon.move(entrance, "West")

        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
