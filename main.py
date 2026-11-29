"""Demo program for the Statistical Analysis Library."""

from statistics_lib import (
    Dataset, CentralTendency, Variability, Distribution, StatisticalSummary,
)

data = Dataset([5, 8, 8, 10, 12, 15])
central = CentralTendency(data)
variability = Variability(data)
distribution = Distribution(data)

print("--- Individual functions ---")
print("Mean               :", round(central.mean(), 4))
print("Median             :", central.median())
print("Mode               :", central.mode())
print("Range              :", variability.data_range())
print("Variance (sample)  :", round(variability.variance(), 4))
print("Std Dev (sample)   :", round(variability.standard_deviation(), 4))
print("Frequency          :", distribution.frequency())
print("Quartiles          :", distribution.quartiles())

print("\n--- Polymorphism: one loop, same analyze() call ---")
for analyzer in [central, variability, distribution]:
    print(f"{type(analyzer).__name__}: {analyzer.analyze()}")

print("\n--- Error handling and encapsulation ---")
for label, action in [
    ("Empty dataset", lambda: CentralTendency(Dataset([]))),
    ("Text value", lambda: Dataset([1, 2, "three"])),
    ("Modify returned list", lambda: data.get_data().append(999)),
]:
    try:
        action()
        print(f"{label}: no error, original data still {data.get_data()}")
    except (TypeError, ValueError) as error:
        print(f"{label}: {type(error).__name__} -> {error}")

print()
StatisticalSummary(data).display_report()
