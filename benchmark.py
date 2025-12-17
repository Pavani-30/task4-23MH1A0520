import csv
import timeit
from custom_csv import CustomCsvReader

def custom_reader():
    for _ in CustomCsvReader("test_data.csv"):
        pass

def standard_reader():
    with open("test_data.csv", newline='', encoding='utf-8') as f:
        for _ in csv.reader(f):
            pass

print("Custom CSV Reader:", timeit.timeit(custom_reader, number=3))
print("Python CSV Reader:", timeit.timeit(standard_reader, number=3))
