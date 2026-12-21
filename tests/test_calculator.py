import unittest

from calculator import add, multiply, sub


class TestCalculator(unittest.TestCase):
    def test_add(self) -> None:
        self.assertEqual(add(10, 5), 15)
        self.assertEqual(add(-3, 3), 0)
        self.assertAlmostEqual(add(1.5, 2.25), 3.75)

    def test_sub(self) -> None:
        self.assertEqual(sub(10, 5), 5)
        self.assertEqual(sub(5, 10), -5)
        self.assertAlmostEqual(sub(5.5, 2.25), 3.25)

    def test_multiply(self) -> None:
        self.assertEqual(multiply(10, 5), 50)
        self.assertEqual(multiply(-3, 4), -12)
        self.assertEqual(multiply(7, 0), 0)
        self.assertAlmostEqual(multiply(2.5, 4.0), 10.0)


if __name__ == "__main__":
    unittest.main()
