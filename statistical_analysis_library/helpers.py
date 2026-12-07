"""Helper functions shared by the library and its demo program."""

import csv
import re


def median_of_sorted(sorted_values):
    """Return the median of a list that is already sorted.

    Args:
        sorted_values (list): Numbers in ascending order.

    Returns:
        float: The middle value, or the average of the two middle values.

    Raises:
        ValueError: If the list is empty.
    """
    count = len(sorted_values)
    if count == 0:
        raise ValueError("Cannot take the median of an empty list.")
    middle = count // 2
    if count % 2 == 1:
        return sorted_values[middle]
    return (sorted_values[middle - 1] + sorted_values[middle]) / 2


def parse_numbers(text):
    """Turn text such as ``"4, 8 15;16"`` into a list of numbers.

    Commas, semicolons, and whitespace all work as separators.

    Args:
        text (str): The text to read.

    Returns:
        list: Whole-number tokens become ``int``; the rest become ``float``.

    Raises:
        TypeError: If ``text`` is not a string.
        ValueError: If a token is not a number.
    """
    if not isinstance(text, str):
        raise TypeError("parse_numbers() needs a string.")
    tokens = [token for token in re.split(r"[,;\s]+", text.strip()) if token]
    numbers_found = []
    for token in tokens:
        try:
            numbers_found.append(int(token))
        except ValueError:
            try:
                numbers_found.append(float(token))
            except ValueError:
                raise ValueError(f"'{token}' is not a number.") from None
    return numbers_found


def read_csv_column(path, column=0):
    """Read one column of a CSV file as a list of numbers.

    Args:
        path (str): Path to the CSV file.
        column (int or str): Column position (0-based) or header name.
            If a name is given, the first row must be a header row.

    Returns:
        list: The numeric values in that column. A non-numeric first row is
        treated as a header and skipped when ``column`` is a position.

    Raises:
        KeyError: If a named column is not in the header.
        ValueError: If a value is not numeric or the column is empty.
    """
    with open(path, newline="", encoding="utf-8") as handle:
        rows = [row for row in csv.reader(handle) if row]

    if not rows:
        raise ValueError("The CSV file is empty.")

    if isinstance(column, str):
        header = [name.strip() for name in rows[0]]
        if column not in header:
            raise KeyError(f"Column '{column}' not found. Available: {header}")
        index = header.index(column)
        body = rows[1:]
    else:
        index = column
        body = rows
        try:
            float(rows[0][index])
        except ValueError:
            body = rows[1:]  # first row looks like a header
        except IndexError:
            raise ValueError(f"Column {column} does not exist.") from None

    values = []
    for line_number, row in enumerate(body, start=1):
        try:
            values.append(parse_numbers(row[index])[0])
        except (IndexError, ValueError):
            raise ValueError(
                f"Row {line_number}: cannot read a number from column {column!r}."
            ) from None
    if not values:
        raise ValueError("No numeric values found in that column.")
    return values


def format_number(value, decimals=2):
    """Format a number for reports.

    Args:
        value (int or float): The number to format.
        decimals (int): Digits after the decimal point.

    Returns:
        str: The number as text, for example ``"3.14"``.
    """
    return f"{value:.{decimals}f}"
