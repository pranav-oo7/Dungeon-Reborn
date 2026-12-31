
import unittest
from unittest.mock import patch
from project import (
    get_player_name,
    show_main_menu,
    show_adventure_menu
)
from project import Player


class TestPlayer(unittest.TestCase):

    def setUp(self):
        self.player = Player("Tester")

    def test_initial_stats(self):
        self.assertEqual(self.player.health, 100)
        self.assertEqual(self.player.stamina, 100)
        self.assertEqual(self.player.level, 1)
        self.assertEqual(self.player.experience, 0)

    def test_take_damage(self):
        self.player.take_damage(20)
        self.assertEqual(self.player.health, 85)

    def test_heal(self):
        self.player.take_damage(30)
        self.player.heal(20)
        self.assertEqual(self.player.health, 95)

    def test_use_stamina(self):
        result = self.player.use_stamina(25)

        self.assertTrue(result)
        self.assertEqual(self.player.stamina, 75)

    def test_insufficient_stamina(self):
        result = self.player.use_stamina(150)

        self.assertFalse(result)
        self.assertEqual(self.player.stamina, 100)

    def test_level_up(self):
        self.player.gain_experience(100)

        self.assertEqual(self.player.level, 2)
        self.assertEqual(self.player.attack, 12)
        self.assertEqual(self.player.defense, 6)
        self.assertEqual(self.player.max_health, 110)

    
    def test_get_player_name(self):
        with patch("builtins.input", side_effect=["", "Pranav"]):
            self.assertEqual(get_player_name(), "Pranav")


    def test_show_main_menu(self):
        with patch("builtins.input", return_value="2"):
            self.assertEqual(show_main_menu(), "2")


    def test_show_adventure_menu(self):
        with patch("builtins.input", return_value="3"):
            self.assertEqual(show_adventure_menu(), "3")



if __name__ == "__main__":
    unittest.main()
