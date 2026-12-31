
import unittest

from creature import Herbivore, Predator, Omnivore


class TestCreature(unittest.TestCase):

    def setUp(self):
        self.herbivore = Herbivore(
            "Glowhorn", 40, 5, 2
        )
        self.predator = Predator(
            "Cave Stalker", 80, 15, 3
        )
        self.omnivore = Omnivore(
            "Mossback", 60, 10, 4
        )

    def test_creature_creation(self):
        self.assertEqual(self.herbivore.health, 40)
        self.assertEqual(self.predator.attack, 15)
        self.assertEqual(self.omnivore.defense, 4)

    def test_take_damage(self):
        self.herbivore.take_damage(10)

        self.assertEqual(self.herbivore.health, 32)

    def test_hunger(self):
        self.herbivore.eat(10)
        self.assertEqual(self.herbivore.hunger, 20)

        self.herbivore.get_hungry(30)
        self.assertEqual(self.herbivore.hunger, 50)

    def test_diet(self):
        self.assertTrue(
            self.herbivore.can_eat("Glowing Mushroom")
        )
        self.assertFalse(
            self.herbivore.can_eat("Herbivore")
        )
        self.assertTrue(
            self.predator.can_eat("Herbivore")
        )


if __name__ == "__main__":
    unittest.main()
