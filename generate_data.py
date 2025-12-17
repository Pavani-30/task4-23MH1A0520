import random

def generate_csv(file_path, rows=10000):
    with open(file_path, 'w', encoding='utf-8') as f:
        for i in range(rows):
            row = [
                f"Name {i}",
                f"Text, with comma {i}",
                f'Quote "inside" {i}',
                f"Line\nBreak {i}",
                str(random.randint(1, 1000))
            ]
            f.write(",".join(f'"{x}"' for x in row) + "\n")

generate_csv("test_data.csv")
