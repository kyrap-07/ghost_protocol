import unittest

from ghost_protocol.core.content_loader import ContentLoader
from ghost_protocol.models.interactables import Door, Key


class TestChapter1Content(unittest.TestCase):
    def setUp(self):
        self.chapter = ContentLoader.load_chapter(1)

    def test_start_room_exists(self):
        self.assertIsNotNone(self.chapter.get_room(self.chapter.start_room))

    def test_every_door_leads_to_a_real_room(self):
        room_ids = {room.room_id for room in self.chapter.rooms}
        for room in self.chapter.rooms:
            for obj in room.objects:
                if isinstance(obj, Door):
                    self.assertIn(obj.leads_to, room_ids, f"{obj.obj_id} is broken")

    def test_every_required_item_can_be_found(self):
        item_ids = {obj.item.item_id for room in self.chapter.rooms
                    for obj in room.objects if isinstance(obj, Key)}
        for room in self.chapter.rooms:
            for obj in room.objects:
                if isinstance(obj, Door) and obj.requires_item:
                    self.assertIn(obj.requires_item, item_ids)

    def test_object_ids_are_unique(self):
        ids = [obj.obj_id for room in self.chapter.rooms for obj in room.objects]
        self.assertEqual(len(ids), len(set(ids)))

    def test_chapter_is_winnable_in_order(self):
        """Simulate a player: take key, open door, reach the lobby."""
        from ghost_protocol.core.game_state import GameState
        from ghost_protocol.models.player import Player
        state = GameState(Player("Tester"), "Easy")
        entrance = self.chapter.get_room("entrance")
        entrance.interact("plant_pot", state)
        result = entrance.interact("main_door", state)
        self.assertEqual(result.move_to, "lobby")


if __name__ == "__main__":
    unittest.main()