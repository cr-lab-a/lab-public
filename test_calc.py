import unittest

from calc import average, last_item


class AverageTests(unittest.TestCase):
    def test_average_of_numeric_sequences(self):
        cases = (
            ([1, 2, 3], 2),
            ((-5, 1, 7, 9), 3),
            ([0.5, 1.5], 1.0),
            ([0, 0, 0], 0),
            ([8, 8, 8], 8),
        )
        for values, expected in cases:
            with self.subTest(values=values):
                self.assertAlmostEqual(average(values), expected)

    def test_average_of_single_value_is_that_value(self):
        self.assertEqual(average([42]), 42)

    def test_average_of_empty_sequence_is_undefined(self):
        with self.assertRaises((ValueError, ZeroDivisionError)):
            average([])

    def test_average_rejects_non_numeric_values(self):
        with self.assertRaises(TypeError):
            average([1, "2"])

    def test_average_does_not_modify_input(self):
        values = [3, 1, 2]
        average(values)
        self.assertEqual(values, [3, 1, 2])


class LastItemTests(unittest.TestCase):
    def test_returns_last_item_from_sequences(self):
        cases = (
            ([1, 2, 3], 3),
            (("first", "last"), "last"),
            ("abc", "c"),
            ([None], None),
        )
        for items, expected in cases:
            with self.subTest(items=items):
                self.assertEqual(last_item(items), expected)

    def test_returns_original_last_object_without_modifying_input(self):
        last = []
        items = [object(), last]
        original = items[:]

        self.assertIs(last_item(items), last)
        self.assertEqual(items, original)

    def test_empty_sequence_raises_index_error(self):
        for items in ([], (), ""):
            with self.subTest(items=items):
                with self.assertRaises(IndexError):
                    last_item(items)
