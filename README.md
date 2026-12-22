# Sales Report Cleaner

Turns messy sales CSV files into clean revenue reports.

- Handles $ signs and commas in prices
- Skips rows with missing or invalid numbers and lists them on screen
- Processes every sales*.csv file in a folder at once

## How to run
1. Put your sales files (columns: item, price, quantity) in the same folder as the script.
2. Run: python clean_sales.py
3. Open the report_*.csv files.
