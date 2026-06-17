import unittest

import word_chain as core


class FixedRng:
    def choice(self, seq):
        return seq[0]


class TestCore(unittest.TestCase):
    def test_config_and_bank_fallback(self):
        self.assertEqual(core.config("bad"), core.config("normal"))
        self.assertEqual(core.word_bank("bad"), core.word_bank("normal"))

    def test_normalize_word(self):
        self.assertEqual(core.normalize_word(" Apple! "), "apple")

    def test_starts_with_required(self):
        self.assertTrue(core.starts_with_required("eagle", "apple"))
        self.assertFalse(core.starts_with_required("tree", "apple"))
        self.assertTrue(core.starts_with_required("tree", None))

    def test_valid_word(self):
        used = {"apple"}
        self.assertTrue(core.valid_word("eagle", "apple", used, "easy"))
        self.assertFalse(core.valid_word("apple", "apple", used, "easy"))
        self.assertFalse(core.valid_word("tree", "apple", used, "easy"))
        self.assertFalse(core.valid_word("zz", "apple", used, "easy"))

    def test_choose_start(self):
        self.assertEqual(core.choose_start("easy", FixedRng()), "apple")

    def test_possible_words(self):
        self.assertEqual(core.possible_words("apple", {"apple"}, "easy"), ["eagle", "earth", "egg"])

    def test_score_for(self):
        self.assertEqual(core.score_for("easy", "eagle", 2), 45)
        self.assertEqual(core.score_for("normal", "eagle", 2), 90)

    def test_final_rating(self):
        self.assertEqual(core.final_rating(300), "legend")
        self.assertEqual(core.final_rating(150), "master")
        self.assertEqual(core.final_rating(1), "learner")
        self.assertEqual(core.final_rating(0), "silent")


if __name__ == "__main__":
    unittest.main()
