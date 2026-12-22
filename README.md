# Sales Report Cleaner

Turns messy sales CSV files into clean revenue reports.

## Features
- Handles $ signs and commas in prices
- Skips rows with missing or invalid numbers and lists them on screen
- Calculates revenue per item and a grand total
- Processes every sales*.csv file in a folder at once

## Example

Input (`sales.csv`):

```
item,price,quantity
Coffee,$4.50,10
Bagel,abc,5
Cake,"$1,200.00",1
```

Output (`report_sales.csv`):

```
item,revenue
Coffee,45.00
Cake,1200.00
Grand Total,1245.00
```

## How to run
Requires Python 3 (nothing extra to install).

1. Put your sales files (columns: item, price, quantity) in the same folder as the script.
2. Run: `python clean_sales.py`
3. Open the `report_*.csv` files.
