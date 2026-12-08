import unittest
from utils.utils import read_input
from year2026.day8.puzzle import part1, part2


class PuzzleTestInput(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.input = read_input(__file__, "input.txt")

    def test_part1_input(self):
        result = part1(self.input)
        self.assertEqual(result, "vhmwnmfnvhmfctvh")

    def test_part2_input(self):
        result = part2(self.input)
        self.assertEqual(result, "mwnctmhmwnctvhfm")
