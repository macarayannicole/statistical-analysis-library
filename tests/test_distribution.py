import unittest

from statistical_analysis_library import Distribution


class TestDistribution(unittest.TestCase):
    def test_frequency_counts_and_order(self):
        result = Distribution([3, 1, 3, 2, 3, 1]).frequency()
        self.assertEqual(result, {1: 2, 2: 1, 3: 3})
        self.assertEqual(list(result), [1, 2, 3])

    def test_quartiles_even_count(self):
        self.assertEqual(
            Distribution([1, 2, 3, 4, 5, 6, 7, 8]).quartiles(),
            {"Q1": 2.5, "Q2": 4.5, "Q3": 6.5},
        )

    def test_quartiles_odd_count(self):
        self.assertEqual(
            Distribution([1, 2, 3, 4, 5, 6, 7]).quartiles(),
            {"Q1": 2, "Q2": 4, "Q3": 6},
        )

    def test_quartiles_known_example(self):
        self.assertEqual(
            Distribution([7, 15, 36, 39, 40, 41]).quartiles(),
            {"Q1": 15, "Q2": 37.5, "Q3": 40},
        )

    def test_quartiles_unsorted_input(self):
        self.assertEqual(Distribution([8, 1, 6, 3, 4, 5, 2, 7]).quartiles()["Q2"], 4.5)

    def test_quartiles_two_values(self):
        self.assertEqual(
            Distribution([10, 20]).quartiles(), {"Q1": 10, "Q2": 15, "Q3": 20}
        )

    def test_quartiles_one_value_rejected(self):
        with self.assertRaises(ValueError):
            Distribution([5]).quartiles()

    def test_quartiles_are_ordered(self):
        q = Distribution([9, 2, 7, 7, 1, 30, 12]).quartiles()
        self.assertLessEqual(q["Q1"], q["Q2"])
        self.assertLessEqual(q["Q2"], q["Q3"])

    def test_analyze_keys(self):
        result = Distribution([1, 2, 3]).analyze()
        self.assertEqual(set(result), {"frequency", "quartiles"})


if __name__ == "__main__":
    unittest.main()
