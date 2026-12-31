
import unittest
from unittest.mock import patch

from project import Player
from creature import Herbivore
from combat import start_combat


class TestCombat(unittest.TestCase):

    def setUp(self):
        self.player = Player("Tester")
        self.enemy = Herbivore("Glowhorn", 10, 1, 0)

    @patch("builtins.input", side_effect=["1"])
    def test_player_wins(self, mock_input):
        result = start_combat(
            self.player, self.enemy, None, None
        )

        self.assertEqual(result, "victory")
        self.assertFalse(self.enemy.is_alive())

    @patch("builtins.input", side_effect=["1"])
    def test_player_defeat(self, mock_input):
        self.enemy.health = 100
        self.enemy.attack = 200

        result = start_combat(
            self.player, self.enemy, None, None
        )

        self.assertEqual(result, "defeat")
        self.assertEqual(self.player.health, 0)


if __name__ == "__main__":
    unittest.main()
