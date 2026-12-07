from .analyzer import StatisticalAnalyzer


def _median(sorted_values):
    n = len(sorted_values)
    mid = n // 2
    if n % 2:
        return sorted_values[mid]
    return (sorted_values[mid - 1] + sorted_values[mid]) / 2


class Distribution(StatisticalAnalyzer):
    def frequency(self):
        counts = {}
        for value in sorted(self.dataset.get_data()):
            counts[value] = counts.get(value, 0) + 1
        return counts

    def quartiles(self):
        values = sorted(self.dataset.get_data())
        n = len(values)
        if n < 2:
            raise ValueError("Quartiles need at least 2 values.")
        lower = values[: n // 2]
        upper = values[(n + 1) // 2:]
        return {
            "Q1": _median(lower),
            "Q2": _median(values),
            "Q3": _median(upper),
        }

    def analyze(self):
        return {
            "frequency": self.frequency(),
            "quartiles": self.quartiles(),
        }
