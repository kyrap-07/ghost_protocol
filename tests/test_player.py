import unittest

from ghost_protocol.models.player import Player


class TestPlayer(unittest.TestCase):
    def test_valid_username(self):
        self.assertEqual(Player("Agent_7").username, "Agent_7")

    def test_username_is_trimmed(self):
        self.assertEqual(Player("  Neo  ").username, "Neo")

    def test_too_short_rejected(self):
        with self.assertRaises(ValueError):
            Player("ab")

    def test_too_long_rejected(self):
        with self.assertRaises(ValueError):
            Player("a" * 17)

    def test_bad_characters_rejected(self):
        with self.assertRaises(ValueError):
            Player("bad name!")

    def test_round_trip(self):
        original = Player("Ghost42")
        copy = Player.from_dict(original.to_dict())
        self.assertEqual(copy.username, "Ghost42")


if __name__ == "__main__":
    unittest.main()