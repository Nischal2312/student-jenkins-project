import unittest
from app import product

class TestApplication(unittest.TestCase):

    def test_positive_numbers(self):
        self.assertEqual(product(10, 5), 50)

    def test_negative_numbers(self):
        self.assertEqual(product(-10, 5), -50)

    def test_zero(self):
        self.assertEqual(product(10, 0), 0)

    def test_two_negative_numbers(self):
        self.assertEqual(product(-4, -5), 20)


if __name__ == "__main__":
    unittest.main()
