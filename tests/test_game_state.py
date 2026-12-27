import unittest

from ghost_protocol.config import DIFFICULTY
from ghost_protocol.core.game_state import GameState
from ghost_protocol.models.player import Player


class TestGameState(unittest.TestCase):
    def test_difficulty_sets_hints_and_time(self):
        state = GameState(Player("Tester"), "Hard")
        self.assertEqual(state.hints_left, DIFFICULTY["Hard"]["hints"])
        self.assertEqual(state.time_left, DIFFICULTY["Hard"]["time_limit"])

    def test_starts_at_chapter_one_with_zero_score(self):
        state = GameState(Player("Tester"), "Easy")
        self.assertEqual(state.chapter, 1)
        self.assertEqual(state.score, 0)

    def test_unknown_difficulty_rejected(self):
        with self.assertRaises(ValueError):
            GameState(Player("Tester"), "Impossible")

    def test_save_load_round_trip(self):
        state = GameState(Player("Tester"), "Medium")
        state.score = 120
        state.chapter = 2
        state.hints_left = 1
        copy = GameState.from_dict(state.to_dict())
        self.assertEqual(copy.to_dict(), state.to_dict())


if __name__ == "__main__":
    unittest.main()