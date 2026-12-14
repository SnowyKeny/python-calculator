import io
import unittest
from contextlib import redirect_stdout
from main import (
    add,
    calculate_average,
    divide,
    multiply,
    parse_number,
    parse_number_list,
    print_menu,
    subtract,
)


class TestCalculator(unittest.TestCase):
    def test_basic_operations(self):
        self.assertEqual(add(10, 5), 15)
        self.assertEqual(subtract(10, 5), 5)
        self.assertEqual(multiply(4, 2.5), 10.0)
        self.assertEqual(divide(10, 2), 5.0)

    def test_average_normal(self):
        self.assertEqual(calculate_average([2, 4, 6, 8]), 5.0)
        self.assertAlmostEqual(calculate_average([-5, 5]), 0.0)

    def test_parse_inputs(self):
        self.assertEqual(parse_number_list("10 20 30"), [10.0, 20.0, 30.0])
        self.assertEqual(parse_number("3,5"), 3.5)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            calculate_average([])
        with self.assertRaises(ValueError):
            parse_number_list("   ")
        with self.assertRaises(ValueError) as ctx:
            parse_number("abc")
        self.assertIn("Введено некорректное число", str(ctx.exception))

    def test_print_menu_output(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            print_menu()
        output = buf.getvalue()
        self.assertIn("Консольный калькулятор", output)


if __name__ == "__main__":
    unittest.main()