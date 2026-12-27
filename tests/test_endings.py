import unittest

from ghost_protocol.models.puzzles.sequence import SequencePuzzle
from ghost_protocol.services.ending_resolver import (
    ENDINGS, resolve_ending,
)


class TestEndings(unittest.TestCase):
    def test_purge_and_leave(self):
        self.assertEqual(resolve_ending("purge", 9, 500, 600), "purge")
        self.assertEqual(resolve_ending("leave", 0, 0, 600), "leave")

    def test_restore_needs_enough_evidence(self):
        self.assertEqual(resolve_ending("restore", 6, 100, 600), "restore")
        self.assertEqual(resolve_ending("restore", 5, 100, 600), "restore_weak")

    def test_patch_needs_all_evidence_and_speed(self):
        self.assertEqual(resolve_ending("patch", 9, 400, 600), "patch")
        self.assertEqual(resolve_ending("patch", 9, 100, 600), "restore_weak")
        self.assertEqual(resolve_ending("patch", 8, 400, 600), "restore_weak")

    def test_unknown_choice_rejected(self):
        with self.assertRaises(ValueError):
            resolve_ending("explode", 9, 400, 600)

    def test_every_ending_is_reachable_and_has_text(self):
        reached = {
            resolve_ending("purge", 0, 0, 600),
            resolve_ending("restore", 9, 0, 600),
            resolve_ending("restore", 0, 0, 600),
            resolve_ending("leave", 0, 0, 600),
            resolve_ending("patch", 9, 600, 600),
        }
        self.assertEqual(reached, set(ENDINGS))


class TestSequence(unittest.TestCase):
    def make(self):
        return SequencePuzzle("s", "Seq", 50, [], ["a", "b", "c", "d"], [2, 1, 4, 3])

    def test_correct_order(self):
        self.assertTrue(self.make().attempt("2, 1, 4, 3"))

    def test_wrong_order(self):
        self.assertFalse(self.make().attempt("1,2,3,4"))

    def test_garbage(self):
        self.assertFalse(self.make().attempt("abc"))


if __name__ == "__main__":
    unittest.main()