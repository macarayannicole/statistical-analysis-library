"""CentralTendency analyzer: mean, median, and mode."""

from collections import Counter

from .analyzer import StatisticalAnalyzer
from .helpers import median_of_sorted


class CentralTendency(StatisticalAnalyzer):
    """Calculate the mean, median, and mode of a dataset."""

    def mean(self):
        """Calculate the arithmetic mean.

        Returns:
            float: The mean of all values.
        """
        data = self._dataset.get_data()
        return sum(data) / len(data)

    def median(self):
        """Calculate the median (middle value).

        Returns:
            float: The middle value, or the average of the two middle values
            when the dataset has an even number of values.
        """
        return median_of_sorted(sorted(self.dataset.get_data()))

    def mode(self):
        """Find the most frequent value(s).

        Returns:
            list: Every value that appears most often, in ascending order.
            An empty list means no value repeats, so there is no mode.
        """
        counts = Counter(self._dataset.get_data())
        highest = max(counts.values())
        if highest == 1:
            return []
        return sorted(value for value, count in counts.items() if count == highest)

    def analyze(self):
        """Run all central tendency calculations.

        Returns:
            dict: keys "mean", "median", and "mode".
        """
        return {"mean": self.mean(), "meadian": self.median(), "mode": self.mode()}
