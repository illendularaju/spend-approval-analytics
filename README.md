# Spend Approval Analytics and Leadership Presentations

## Overview

Presentation slides for the executive leadership team (XLT) to review and approve spend above the approval limit. The analysis behind the slides finds delays at each approval level and checks savings data.

## Problem

Spend above the limit needs senior approval. Requests can wait a long time. Leaders needed to see where the time goes, and needed to trust the savings numbers before they approve spend.

## What I built

- Analysis of request data from start to finish, split by approval level.
- Measures of time taken at each level to find where delays happen.
- Checks on savings data to confirm the claimed savings are correct.
- Clear slides for XLT that show the key facts, the delay points, and a clear ask.
- Short, direct wording and simple charts so leaders can decide in one meeting.

## Tools

Python (pandas), SQL, Excel, PowerPoint

## Sample code

This repo includes a small runnable example. It uses **fake sample data** with 12 spend requests. It is not company data.

Files:

- `approval_lag_analysis.py` - the analysis script.
- `sample_approvals.csv` - fake sample data. Each request has dates at each approval level, plus claimed and verified savings.

How to run:

```
pip install pandas
python approval_lag_analysis.py
```

What the script shows:

1. Average, median, and maximum days spent at each approval level.
2. How many requests wait longer than the 7-day delay limit at each level.
3. The slowest approval step and the average wait by category.
4. Claimed savings compared with verified savings, and the requests with the largest gap.

It writes the full results to `analyzed_approvals.csv`.

## Outcome

Leaders see where approvals slow down and can act on the causes. They approve spend with verified savings data. The slides turn analysis into a clear decision.

Note: The real project is work done for my employer. The data and slides belong to the company. This page describes my approach, and the code here uses sample data. I can walk through the method in an interview.
