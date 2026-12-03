"""file input and output using csv files"""
import csv
import os

def save_csv(path, header, rows):
    """writes a header and row a csv file"""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
        with open(path, 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(header)
            writer.writerows(rows)

def load_csv(path):
    """return the data rows of a csv file
    a missing file is treated as an empty data set so the program can start fresh on the first run """
    try:
        with open(path, newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            next(reader, None)
            return [row for row in reader if row]
    except FileNotFoundError:
        return []

