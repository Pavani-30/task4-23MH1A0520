from custom_csv import CustomCsvReader, CustomCsvWriter

reader = CustomCsvReader("test_data.csv")
for row in reader:
    print(row)

writer = CustomCsvWriter("output.csv")
writer.writerows([
    ["Name", "Age", "City"],
    ["Pavani", 21, "Hyderabad"]
])
writer.close()
