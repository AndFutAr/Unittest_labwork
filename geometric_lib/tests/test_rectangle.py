import unittest
from geometric_lib.Scripts.rectangle import area, perimeter


class TestRectangle(unittest.TestCase):
    def test_zero_mul(self):
        res = area(10, 0)
        self.assertEqual(res, 0)

    def test_square_mul(self):
        res = area(10, 10)
        self.assertEqual(res, 100)

    def test_perimeter(self):
        res = perimeter(5, 10)
        self.assertEqual(res, 30)

    def test_zero_perimeter(self):
        res = perimeter(0, 0)
        self.assertEqual(res, 0)


