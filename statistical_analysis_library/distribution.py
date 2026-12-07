"""Distribution analyzer: frequency distribution and quartiles."""

from collections import Counter

from .analyzer import StatisticalAnalyzer
from .helpers import median_of_sorted


class Distribution(StatisticalAnalyzer):
    """Finds how often each value occurs and splits the data into quartiles."""

    def frequency(self):
        """Count how many times each value appears.

        Returns:
            dict: Each value mapped to its count, ordered by value.
        """
        counts = Counter(self._dataset.get_data())
        return {value: counts[value] for value in sorted(counts)}

    def quartiles(self):
        """Calculate the quartiles with the median-of-halves method.

        Q2 is the median. Q1 is the median of the lower half and Q3 is the
        median of the upper half. For an odd number of values the middle value
        is left out of both halves.

        Returns:
            dict: Keys ``"Q1"``, ``"Q2"``, and ``"Q3"``.

        Raises:
            ValueError: If the dataset has fewer than 2 values.
        """
        data = sorted(self._dataset.get_data())
        count = len(data)
        if count < 2:
            raise ValueError("Quartiles need at least 2 values.")
        lower_half = data[: count // 2]
        upper_half = data[(count + 1) // 2:]
        return {
            "Q1": median_of_sorted(lower_half),
            "Q2": median_of_sorted(data),
            "Q3": median_of_sorted(upper_half),
        }

    def analyze(self):
        """Run the frequency and quartile calculations.

        Returns:
            dict: Keys ``"frequency"`` and ``"quartiles"``.
        """
        return {"frequency": self.frequency(), "quartiles": self.quartiles()}
