import unittest

from ghost_protocol.models.puzzles.base import Puzzle
from ghost_protocol.models.puzzles.cipher import CipherPuzzle
from ghost_protocol.models.puzzles.code_lock import CodeLockPuzzle
from ghost_protocol.models.puzzles.log_analysis import LogAnalysisPuzzle


class TestCodeLock(unittest.TestCase):
    def make(self):
        return CodeLockPuzzle("p", "Lock", 30, ["h1", "h2"], "1403")

    def test_correct_code(self):
        self.assertTrue(self.make().attempt(" 1403 "))

    def test_wrong_code_counts_attempt(self):
        puzzle = self.make()
        self.assertFalse(puzzle.attempt("0000"))
        self.assertEqual(puzzle.attempts, 1)

    def test_hints_run_out(self):
        puzzle = self.make()
        self.assertEqual(puzzle.get_hint(), "h1")
        self.assertEqual(puzzle.get_hint(), "h2")
        self.assertIsNone(puzzle.get_hint())

    def test_base_class_is_abstract(self):
        with self.assertRaises(TypeError):
            Puzzle("p", "t", 1, [])


class TestCipher(unittest.TestCase):
    def make(self):
        return CipherPuzzle("c", "Cipher", 30, ["h"], "PHISHING", 3)

    def test_prompt_shows_encoded_text(self):
        self.assertIn("SKLVKLQJ", self.make().get_prompt())

    def test_correct_answer_any_case(self):
        self.assertTrue(self.make().attempt("phishing"))

    def test_wrong_answer(self):
        self.assertFalse(self.make().attempt("SKLVKLQJ"))


class TestLogAnalysis(unittest.TestCase):
    def make(self):
        return LogAnalysisPuzzle("l", "Log", 40, [], ["a", "b", "c", "d"], [2, 3])

    def test_correct_lines(self):
        self.assertTrue(self.make().attempt("3, 2"))

    def test_missing_line_fails(self):
        self.assertFalse(self.make().attempt("2"))

    def test_extra_line_fails(self):
        self.assertFalse(self.make().attempt("1,2,3"))

    def test_garbage_input_fails(self):
        self.assertFalse(self.make().attempt("abc"))


if __name__ == "__main__":
    unittest.main()