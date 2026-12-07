from .central_tendency import CentralTendency
from .dataset import Dataset
from .distribution import Distribution
from .variability import Variability


class StatisticalSummary:
    def __init__(self, dataset, sample=False):
        if not isinstance(dataset, Dataset):
            dataset = Dataset(dataset)
        if len(dataset) == 0:
            raise ValueError("Dataset cannot be empty.")
        self._dataset = dataset
        self._sample = bool(sample)
        self._central = CentralTendency(dataset)
        self._variability = Variability(dataset, sample=self._sample)
        self._distribution = Distribution(dataset)

    @property
    def dataset(self):
        return self._dataset

    def summarize(self):
        data = self._dataset.get_data()
        quartiles = self._distribution.quartiles() if len(data) >= 2 else None
        return {
            "count": len(data),
            "minimum": min(data),
            "maximum": max(data),
            "sample": self._sample,
            "central_tendency": {
                "mean": self._central.mean(),
                "median": self._central.median(),
                "mode": self._central.mode(),
            },
            "variability": {
                "range": self._variability.data_range(),
                "variance": self._variability.variance(),
                "standard_deviation": self._variability.standard_deviation(),
            },
            "distribution": {
                "frequency": self._distribution.frequency(),
                "quartiles": quartiles,
            },
        }

    def report_text(self):
        s = self.summarize()
        c, v, d = s["central_tendency"], s["variability"], s["distribution"]
        kind = "sample, n - 1" if s["sample"] else "population, n"
        mode = ", ".join(_fmt(m) for m in c["mode"]) if c["mode"] else "none (no value repeats)"
        line = "=" * 44

        lines = [
            line,
            "STATISTICAL SUMMARY REPORT",
            line,
            f"Count   : {s['count']}",
            f"Minimum : {_fmt(s['minimum'])}",
            f"Maximum : {_fmt(s['maximum'])}",
            "",
            "Central Tendency",
            "-" * 44,
            f"Mean    : {_fmt(c['mean'])}",
            f"Median  : {_fmt(c['median'])}",
            f"Mode    : {mode}",
            "",
            f"Variability ({kind})",
            "-" * 44,
            f"Range              : {_fmt(v['range'])}",
            f"Variance           : {_fmt(v['variance'])}",
            f"Standard deviation : {_fmt(v['standard_deviation'])}",
            "",
            "Distribution",
            "-" * 44,
        ]
        if d["quartiles"] is None:
            lines.append("Quartiles : need at least 2 values")
        else:
            for name, value in d["quartiles"].items():
                lines.append(f"{name:<9} : {_fmt(value)}")
        lines.append("")
        lines.append("Frequency")
        for value, count in d["frequency"].items():
            lines.append(f"  {_fmt(value):>10} : {count}")
        lines.append(line)
        return "\n".join(lines)

    def display_report(self):
        print(self.report_text())


def _fmt(value, places=4):
    if isinstance(value, float) and not value.is_integer():
        return f"{value:.{places}f}".rstrip("0").rstrip(".")
    return str(int(value)) if isinstance(value, float) else str(value)
