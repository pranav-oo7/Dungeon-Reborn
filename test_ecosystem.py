
import unittest

from dungeon import Dungeon
from ecosystem import Ecosystem
from creature import Herbivore


class TestEcosystem(unittest.TestCase):

    def setUp(self):
        self.dungeon = Dungeon()
        self.ecosystem = Ecosystem(self.dungeon)

        self.room = self.dungeon.rooms["Entrance Chamber"]
        self.creature = Herbivore("Test Herbivore", 40, 5, 2)

        self.ecosystem.add_creature(self.room, self.creature)

    def test_add_creature(self):
        creatures = self.ecosystem.get_creatures(self.room)

        self.assertIn(self.creature, creatures)

    def test_remove_creature(self):
        result = self.ecosystem.remove_creature(
            self.room, self.creature
        )

        self.assertTrue(result)
        self.assertNotIn(
            self.creature,
            self.ecosystem.get_creatures(self.room)
        )

    def test_move_creature(self):
        destination = self.room.get_exit("North")

        result = self.ecosystem.move_creature(
            self.creature, self.room, destination
        )

        self.assertTrue(result)
        self.assertNotIn(
            self.creature,
            self.ecosystem.get_creatures(self.room)
        )
        self.assertIn(
            self.creature,
            self.ecosystem.get_creatures(destination)
        )


if __name__ == "__main__":
    unittest.main()
