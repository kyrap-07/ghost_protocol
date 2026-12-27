import unittest

from ghost_protocol.models.evidence import Evidence, EvidenceLog
from ghost_protocol.models.inventory import Inventory, Item


class TestInventory(unittest.TestCase):
    def test_add_and_has(self):
        inv = Inventory()
        self.assertTrue(inv.add(Item("key", "Key")))
        self.assertTrue(inv.has("key"))

    def test_duplicate_rejected(self):
        inv = Inventory()
        inv.add(Item("key", "Key"))
        self.assertFalse(inv.add(Item("key", "Key")))
        self.assertEqual(len(inv), 1)

    def test_remove(self):
        inv = Inventory()
        inv.add(Item("key", "Key"))
        self.assertTrue(inv.remove("key"))
        self.assertFalse(inv.remove("key"))

    def test_round_trip(self):
        inv = Inventory()
        inv.add(Item("key", "Key", "shiny"))
        copy = Inventory.from_list(inv.to_list())
        self.assertEqual(copy.to_list(), inv.to_list())


class TestEvidenceLog(unittest.TestCase):
    def test_key_count(self):
        log = EvidenceLog()
        log.add(Evidence("a", "A", True))
        log.add(Evidence("b", "B", False))
        log.add(Evidence("c", "C", True))
        self.assertEqual(log.key_count(), 2)

    def test_duplicate_rejected(self):
        log = EvidenceLog()
        self.assertTrue(log.add(Evidence("a", "A")))
        self.assertFalse(log.add(Evidence("a", "A")))


if __name__ == "__main__":
    unittest.main()