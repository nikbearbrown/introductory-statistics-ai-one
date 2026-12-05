from fractions import Fraction
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lab"))
from repeated_looks import critical, paired_counts, tail


class RepeatedLooksTests(unittest.TestCase):
    def test_critical_counts(self):
        self.assertEqual(critical(5), set())
        self.assertEqual(critical(6), {0, 6})
        self.assertEqual(critical(12), {0, 1, 2, 10, 11, 12})

    def test_boundary_exactness(self):
        self.assertEqual(tail(12, 2), Fraction(158, 4096))
        self.assertEqual(tail(12, 3), Fraction(598, 4096))
        self.assertEqual(tail(5, 0), Fraction(1, 16))

    def test_early_and_final(self):
        self.assertEqual(paired_counts(6), dict(early=128, final=158, both=44, either=242))

    def test_transfer_plan(self):
        self.assertEqual(paired_counts(5), dict(early=0, final=158, both=0, either=158))
