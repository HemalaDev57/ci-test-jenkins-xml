import sys, os, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from calculator import add, subtract, multiply, divide

class CalculatorTest(unittest.TestCase):
    def test_add(self): self.assertEqual(5, add(2, 3))
    def test_subtract(self): self.assertEqual(1, subtract(3, 2))
    def test_multiply_fail(self): self.assertEqual(99, multiply(2, 3))  # deliberate fail
    @unittest.skip("not yet implemented")
    def test_divide(self): self.assertEqual(5, divide(10, 2))
    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(1, 0)
