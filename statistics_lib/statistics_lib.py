"""Statistical Analysis Library.

* Encapsulation  - Dataset keeps its data private (-data) and exposes it
                   only through validated methods.
* Inheritance    - CentralTendency, Variability, and Distribution inherit
                   from the abstract class StatisticalAnalyzer.
* Polymorphism   - each analyzer implements its own analyze() method.
"""

from abc import ABC, abstractmethod


class Dataset:
    """Stores and validates a collection of numeric values."""

    def __init__(self, values=None):
        """Create a dataset.

        Args:
            values (list, optional): Initial numeric values.

        Raises:
            TypeError: If any value is not a number.
        """
        self._data = []
        if values:
            self.load_data(values)

    def load_data(self, values):
        """Load numeric values into the dataset, replacing existing data.

        Args:
            values (list): The numbers to load.

        Returns:
            list: A copy of the loaded data.

        Raises:
            TypeError: If any value is not an int or float.
        """
        for value in values:
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise TypeError(
                    f"Invalid value {value!r}: only numbers are allowed."
                )
        self._data = list(values)
        return self.get_data()

    def get_data(self):
        """Return a copy of the data so the original cannot be modified.

        Returns:
            list: A copy of the stored values.
        """
        return list(self._data)

    def validate_data(self):
        """Check that the dataset is usable for analysis.

        Returns:
            bool: True if the dataset is not empty and every value is
            numeric, otherwise False.
        """
        return len(self._data) > 0 and all(
            isinstance(v, (int, float)) and not isinstance(v, bool)
            for v in self._data
        )


class StatisticalAnalyzer(ABC):
    """Abstract base class for all analyzers (inheritance)."""

    def __init__(self, dataset):
        """Attach a dataset to this analyzer.

        Args:
            dataset (Dataset): The dataset to analyze.

        Raises:
            TypeError: If dataset is not a Dataset object.
            ValueError: If the dataset is empty or invalid.
        """
        if not isinstance(dataset, Dataset):
            raise TypeError("dataset must be a Dataset object.")
        if not dataset.validate_data():
            raise ValueError("The dataset is empty or contains invalid data.")
        self._dataset = dataset

    @abstractmethod
    def analyze(self):
        """Run the analysis. Must be implemented by child classes.

        Returns:
            dict: The analysis results.
        """


class CentralTendency(StatisticalAnalyzer):
    """Mean, median, and mode."""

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
            float: The middle value, or the average of the two middle
            values when the number of values is even.
        """
        data = sorted(self._dataset.get_data())
        n = len(data)
        mid = n // 2
        if n % 2 == 1:
            return data[mid]
        return (data[mid - 1] + data[mid]) / 2

    def mode(self):
        """Find the most frequent value(s).

        Returns:
            list: All modes in ascending order, or an empty list if
            every value appears only once (no mode).
        """
        counts = {}
        for value in self._dataset.get_data():
            counts[value] = counts.get(value, 0) + 1
        highest = max(counts.values())
        if highest == 1:
            return []
        return sorted(v for v, c in counts.items() if c == highest)

    def analyze(self):
        """Run all central tendency measures.

        Returns:
            dict: {"mean": float, "median": float, "mode": list}
        """
        return {"mean": self.mean(), "median": self.median(),
                "mode": self.mode()}


class Variability(StatisticalAnalyzer):
    """Range, variance, and standard deviation."""

    def __init__(self, dataset, sample=True):
        """Create a variability analyzer.

        Args:
            dataset (Dataset): The dataset to analyze.
            sample (bool): True for sample formulas (n - 1),
                False for population formulas (n).
        """
        super().__init__(dataset)
        self._sample = sample

    def data_range(self):
        """Calculate the range.

        Returns:
            float: Maximum value minus minimum value.
        """
        data = self._dataset.get_data()
        return max(data) - min(data)

    def variance(self):
        """Calculate the variance.

        Returns:
            float: The sample or population variance.

        Raises:
            ValueError: If sample variance is requested for one value.
        """
        data = self._dataset.get_data()
        n = len(data)
        if self._sample and n < 2:
            raise ValueError("Sample variance needs at least 2 values.")
        mean = sum(data) / n
        squared_diffs = sum((x - mean) ** 2 for x in data)
        return squared_diffs / (n - 1 if self._sample else n)

    def standard_deviation(self):
        """Calculate the standard deviation.

        Returns:
            float: The square root of the variance.
        """
        return self.variance() ** 0.5

    def analyze(self):
        """Run all variability measures.

        Returns:
            dict: {"range": float, "variance": float,
            "standard_deviation": float}
        """
        return {"range": self.data_range(), "variance": self.variance(),
                "standard_deviation": self.standard_deviation()}


class Distribution(StatisticalAnalyzer):
    """Frequency distribution and quartiles."""

    @staticmethod
    def _median(values):
        """Return the median of an already sorted list."""
        n = len(values)
        mid = n // 2
        if n % 2 == 1:
            return values[mid]
        return (values[mid - 1] + values[mid]) / 2

    def frequency(self):
        """Count how many times each value appears.

        Returns:
            dict: Mapping of value -> frequency, sorted by value.
        """
        counts = {}
        for value in sorted(self._dataset.get_data()):
            counts[value] = counts.get(value, 0) + 1
        return counts

    def quartiles(self):
        """Calculate Q1, Q2, and Q3 (median-of-halves method).

        The median is excluded from both halves when the number of
        values is odd.

        Returns:
            dict: {"Q1": float, "Q2": float, "Q3": float}
        """
        data = sorted(self._dataset.get_data())
        n = len(data)
        lower = data[: n // 2]
        upper = data[(n + 1) // 2:]
        return {
            "Q1": self._median(lower) if lower else data[0],
            "Q2": self._median(data),
            "Q3": self._median(upper) if upper else data[-1],
        }

    def analyze(self):
        """Run the distribution analysis.

        Returns:
            dict: {"frequency": dict, "quartiles": dict}
        """
        return {"frequency": self.frequency(), "quartiles": self.quartiles()}


class StatisticalSummary:
    """Combines all analyzers into one organized report (composition)."""

    def __init__(self, dataset):
        """Create a summary for a dataset.

        Args:
            dataset (Dataset): The dataset to summarize.
        """
        self._dataset = dataset
        self._central = CentralTendency(dataset)
        self._variability = Variability(dataset)
        self._distribution = Distribution(dataset)

    def summarize(self):
        """Combine the results of all analyzers.

        Returns:
            dict: {"central_tendency": dict, "variability": dict,
            "distribution": dict}
        """
        return {
            "central_tendency": self._central.analyze(),
            "variability": self._variability.analyze(),
            "distribution": self._distribution.analyze(),
        }

    def display_report(self):
        """Print a formatted statistical report.

        Returns:
            None
        """
        summary = self.summarize()
        print("=" * 42)
        print("STATISTICAL SUMMARY REPORT")
        print("=" * 42)
        print(f"Data  : {sorted(self._dataset.get_data())}")
        print(f"Count : {len(self._dataset.get_data())}")
        for section, results in summary.items():
            print("-" * 42)
            print(section.replace("_", " ").title())
            for name, value in results.items():
                if isinstance(value, float):
                    value = round(value, 4)
                print(f"  {name:<20}: {value}")
        print("=" * 42)
      
