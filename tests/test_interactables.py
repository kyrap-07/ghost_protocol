import unittest

from ghost_protocol.core.game_state import GameState
from ghost_protocol.models.evidence import Evidence
from ghost_protocol.models.interactables import Clue, Door, Key, create_interactable
from ghost_protocol.models.inventory import Item
from ghost_protocol.models.player import Player


def new_state() -> GameState:
    return GameState(Player("Tester"), "Easy")


class TestInteractables(unittest.TestCase):
    def test_clue_adds_evidence_and_score_once(self):
        state = new_state()
        clue = Clue("c", "Clue", (0, 0, 1, 1), "text", Evidence("e", "E"), points=10)
        clue.interact(state)
        clue.interact(state)
        self.assertEqual(len(state.evidence), 1)
        self.assertEqual(state.score, 10)

    def test_key_goes_to_inventory_once(self):
        state = new_state()
        key = Key("k", "Pot", (0, 0, 1, 1), Item("brass", "Brass Key"), points=5)
        key.interact(state)
        key.interact(state)
        self.assertTrue(state.inventory.has("brass"))
        self.assertEqual(state.score, 5)

    def test_door_locked_without_item(self):
        state = new_state()
        door = Door("d", "Door", (0, 0, 1, 1), "next", requires_item="brass")
        result = door.interact(state)
        self.assertIsNone(result.move_to)

    def test_door_opens_with_item(self):
        state = new_state()
        state.inventory.add(Item("brass", "Brass Key"))
        door = Door("d", "Door", (0, 0, 1, 1), "next", requires_item="brass")
        result = door.interact(state)
        self.assertEqual(result.move_to, "next")
        self.assertIn("unlocked:d", state.flags)

    def test_door_stays_unlocked(self):
        state = new_state()
        state.inventory.add(Item("brass", "Brass Key"))
        door = Door("d", "Door", (0, 0, 1, 1), "next", requires_item="brass")
        door.interact(state)
        state.inventory.remove("brass")
        self.assertEqual(door.interact(state).move_to, "next")

    def test_factory_builds_right_class(self):
        data = {"type": "door", "id": "d", "name": "D",
                "rect": [0, 0, 1, 1], "leads_to": "x"}
        self.assertIsInstance(create_interactable(data), Door)

    def test_factory_rejects_unknown_type(self):
        with self.assertRaises(ValueError):
            create_interactable({"type": "ghost", "id": "g", "name": "G",
                                 "rect": [0, 0, 1, 1]})

    def test_full_state_round_trip(self):
        state = new_state()
        state.inventory.add(Item("brass", "Brass Key"))
        state.evidence.add(Evidence("e", "E", True))
        state.flags.add("unlocked:d")
        copy = GameState.from_dict(state.to_dict())
        self.assertEqual(copy.to_dict(), state.to_dict())


if __name__ == "__main__":
    unittest.main()