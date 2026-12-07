# Sales CSV Cleaner

A Python script that turns messy sales spreadsheets into a clean revenue report.

## What it does
- Calculates revenue (price x quantity) for each item
- Handles prices like `$4.00` and `$1,200.00`
- Skips rows with missing or invalid data and tells you which ones
- Prints a grand total and writes a clean `report.csv`

## How to use
1. Put your file in the same folder as `csv_cleaner.py`
2. Call `clean_sales("your_file.csv", "report.csv")`
3. Run `python csv_cleaner.py`

## Example
Input: `sales2.csv`  
Output: `report2.csv`
