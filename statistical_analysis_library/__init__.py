"""Statistical Analysis Library: basic statistics for numeric datasets."""

from .analyzer import StatisticalAnalyzer
from .central_tendency import CentralTendency
from .dataset import Dataset
from .distribution import Distribution
from .summary import StatisticalSummary
from .variability import Variability

__all__ = [
    "Dataset",
    "StatisticalAnalyzer",
    "CentralTendency",
    "Variability",
    "Distribution",
    "StatisticalSummary",
]
__version__ = "1.0.0"

