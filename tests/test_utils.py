"""Tests for utility functions."""

import unittest
from src.utils import helper

class TestUtils(unittest.TestCase):
    def test_helper(self):
        self.assertEqual(helper(), "helping")

if __name__ == "__main__":
    unittest.main()
