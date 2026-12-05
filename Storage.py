"""File input/output helpers using CSV files."""

import csv
import os


def save_csv(path, header, rows):
    """Write a header and rows to a CSV file, creating folders if needed."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(header)
        writer.writerows(rows)


def load_csv(path):
    """Return the data rows of a CSV file (without header).

    A missing file is treated as an empty data set so the program can
    start fresh on first run.
    """
    try:
        with open(path, newline="", encoding="utf-8") as csv_file:
            reader = csv.reader(csv_file)
            next(reader, None)  # skip header
            return [row for row in reader if row]
    except FileNotFoundError:
        return []

