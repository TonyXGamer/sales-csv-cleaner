import csv
from pathlib import Path

def clean_sales(input_path, output_path):
    with open(output_path, 'w', newline="") as output:
        writer = csv.writer(output)
        writer.writerow(['item', 'revenue'])
        with open(input_path, newline="") as file:
            total = 0
            for row in csv.DictReader(file):
                try:
                    price = float(row["price"].replace('$', '').replace(',', ''))
                    quantity = int(row["quantity"])
                    revenue = price * quantity
                    print(f"{row['item']}: {revenue:.2f}")
                    writer.writerow([row['item'], f"{revenue:.2f}"])
                    total += revenue
                except (ValueError, TypeError, AttributeError):
                    print(f"Skipped {row['item']}: missing or invalid number")
            print(f"Grand Total: {total:.2f}")
            writer.writerow(['Grand Total', f"{total:.2f}"])


# main code

for path in Path('.').glob('sales*.csv'):
    clean_sales(path, f"report_{path.stem}.csv")