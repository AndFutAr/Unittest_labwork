import unittest
from geometric_lib.Scripts.circle import area, perimeter


class TestCircle(unittest.TestCase):
    def test_zero_area(self):
        res = area(0)
        self.assertAlmostEqual(res, 0)

    def test_area(self):
        res = area(10)
        self.assertAlmostEqual(res, 314.159265, places=5)

    def test_zero_perimeter(self):
        res = perimeter(0)
        self.assertAlmostEqual(res, 0)

    def test_perimeter(self):
        res = perimeter(10)
        self.assertAlmostEqual(res, 62.831853, places=5)