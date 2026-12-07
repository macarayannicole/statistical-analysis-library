import unittest

from statistical_analysis_library import Dataset, Distribution, StatisticalAnalyzer


class TestDistribution(unittest.TestCase):
    def test_is_analyzer(self):
        self.assertIsInstance(Distribution([1, 2]), StatisticalAnalyzer)

    def test_frequency_counts(self):
        self.assertEqual(Distribution([3, 1, 3, 2, 3]).frequency(), {1: 1, 2: 1, 3: 3})

    def test_frequency_ordered_by_value(self):
        self.assertEqual(list(Distribution([9, 2, 5, 2]).frequency()), [2, 5, 9])

    def test_frequency_floats(self):
        self.assertEqual(Distribution([1.5, 1.5, 2.0]).frequency(), {1.5: 2, 2.0: 1})

    def test_quartiles_even(self):
        self.assertEqual(
            Distribution([85, 90, 78, 92, 88, 76, 95, 85, 89, 85]).quartiles(),
            {"Q1": 85, "Q2": 86.5, "Q3": 90},
        )

    def test_quartiles_odd_excludes_middle(self):
        self.assertEqual(
            Distribution([1, 2, 3, 4, 5, 6, 7]).quartiles(),
            {"Q1": 2, "Q2": 4, "Q3": 6},
        )

    def test_quartiles_two_values(self):
        self.assertEqual(Distribution([4, 8]).quartiles(), {"Q1": 4, "Q2": 6.0, "Q3": 8})

    def test_quartiles_need_two_values(self):
        with self.assertRaises(ValueError):
            Distribution([5]).quartiles()

    def test_quartiles_do_not_change_dataset(self):
        data = Dataset([3, 1, 2])
        Distribution(data).quartiles()
        self.assertEqual(data.get_data(), [3, 1, 2])

    def test_analyze(self):
        result = Distribution([1, 2, 2, 3]).analyze()
        self.assertEqual(set(result), {"frequency", "quartiles"})
        self.assertEqual(result["frequency"], {1: 1, 2: 2, 3: 1})

    def test_invalid_data(self):
        with self.assertRaises(ValueError):
            Distribution([])
        with self.assertRaises(TypeError):
            Distribution(["a"])


if __name__ == "__main__":
    unittest.main()
