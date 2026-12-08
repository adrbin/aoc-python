import unittest
from utils.utils import read_input
from year2026.day8.puzzle import part1, part2


class PuzzleTestSample(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.input = read_input(__file__, "input_sample.txt")

    def test_part1_sample(self):
        result = part1(self.input)
        self.assertEqual(result, "dceacbed")

    def test_part2_sample(self):
        result = part2(self.input)
        self.assertEqual(result, "edebcaac")
