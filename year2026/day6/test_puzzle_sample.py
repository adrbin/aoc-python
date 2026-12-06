import unittest
from utils.utils import read_input
from year2026.day6.puzzle import part1, part2


class PuzzleTestSample(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.input = read_input(__file__, "input_sample.txt")

    def test_part1_sample(self):
        result = part1(self.input)
        self.assertEqual(result, 6)

    def test_part2_sample(self):
        result = part2(self.input, ((11, 20), (10, 22), (12, 20)), target_id=7)
        self.assertEqual(result, "12,22")
