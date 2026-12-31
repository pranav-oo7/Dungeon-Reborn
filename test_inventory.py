
import unittest

from inventory import Inventory
from project import Player


class TestInventory(unittest.TestCase):

    def setUp(self):
        self.inventory = Inventory()
        self.player = Player("Tester")

    def test_add_item(self):
        result = self.inventory.add_item("Potion", 0.5, 2)

        self.assertTrue(result)
        self.assertEqual(self.inventory.items["Potion"]["quantity"], 2)

    def test_inventory_capacity(self):
        result = self.inventory.add_item("Stone", 5, 5)

        self.assertFalse(result)
        self.assertEqual(self.inventory.get_total_weight(), 0)

    def test_remove_item(self):
        self.inventory.add_item("Potion", 0.5, 3)
        result = self.inventory.remove_item("Potion", 1)

        self.assertTrue(result)
        self.assertEqual(self.inventory.items["Potion"]["quantity"], 2)

    def test_use_health_potion(self):
        self.inventory.add_item(
            "Health Potion", 0.5, 1, "healing", 30
        )
        self.player.take_damage(40)

        result = self.inventory.use_item("Health Potion", self.player)

        self.assertTrue(result)
        self.assertEqual(self.player.health, 95)
        self.assertNotIn("Health Potion", self.inventory.items)

    def test_use_energy_food(self):
        self.inventory.add_item(
            "Energy Food", 0.3, 1, "stamina", 25
        )
        self.player.use_stamina(40)

        result = self.inventory.use_item("Energy Food", self.player)

        self.assertTrue(result)
        self.assertEqual(self.player.stamina, 85)


if __name__ == "__main__":
    unittest.main()
