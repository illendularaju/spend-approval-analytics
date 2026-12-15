# 3-Year Spend Analysis Automation with Alteryx

## Overview

A dynamic Alteryx workflow that keeps a 3-year view of company spend current. It downloads new data from set endpoints, then cleans, combines, and summarizes the data with little manual work.

## Problem

Spend data came from many sources and changed often. Manual updates were slow and easy to get wrong. Leaders needed a current view without waiting for a rebuild each time.

## What I built

- A workflow that connects to set data endpoints and pulls new files automatically.
- Cleaning steps that fix formats, remove duplicates, and handle missing values.
- Combining steps that join spend data into one table across 3 years.
- Summary outputs by category, supplier, and time period for review.
- A repeatable process so the analysis runs the same way each time.

## Tools

Alteryx, Excel, Python (pandas)

## Sample code

The real workflow runs in Alteryx. This repo includes a small Python version of the same steps, so anyone can run it. It uses **fake sample data** with 14 spend rows, including one duplicate and one incomplete row. It is not company data.

Files:

- `spend_analysis.py` - the script.
- `spend_sample.csv` - fake sample data.

How to run:

```
pip install pandas
python spend_analysis.py
```

What the script does:

1. Loads the spend data.
2. Cleans text, removes 1 duplicate invoice, and drops 1 incomplete row.
3. Adds the year so the report covers 3 years.
4. Summarizes spend by year, category, and supplier.
5. Saves the cleaned data to `spend_summary.csv`.

## Outcome

The workflow gives a current spend view with minimal manual effort. It frees time for analysis and reduces manual errors.

Note: The real project is work done for my employer. The data and the workflow belong to the company. The code here uses sample data. I can walk through the design in an interview.
