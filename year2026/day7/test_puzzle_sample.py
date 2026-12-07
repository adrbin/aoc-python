import unittest
from utils.utils import read_input
from year2026.day7.puzzle import part1, part2


class PuzzleTestSample(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.input = read_input(__file__, "input_sample.txt")

    def test_part1_sample(self):
        result = part1(self.input)
        self.assertEqual(result, "10185,13797")

    def test_part2_sample(self):
        lines = self.input + ["MARK is at 10000,14000", "MARK is between X and E"]
        self.assertEqual(part2(lines), "9621,14112")
