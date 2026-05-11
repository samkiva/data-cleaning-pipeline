# Data Cleaning Pipeline 🧹

> A systematic, end-to-end data cleaning pipeline built in Python — from raw messy data to analysis-ready dataset.

![Python](https://img.shields.io/badge/Python-3.13-blue?style=flat-square)
![Pandas](https://img.shields.io/badge/Pandas-3.0-green?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

---

## Overview

Real-world data is messy. This project demonstrates a professional data cleaning workflow applied to a crime dataset with intentional real-world issues: missing values, inconsistent casing, mixed data types, duplicate rows, and mixed date formats.

The pipeline transforms 1050 raw rows into 1000 clean, analysis-ready records with zero missing values.

---

## What Gets Cleaned

| Issue | Before | After |
|---|---|---|
| Duplicate rows | 50 duplicates | Removed |
| Crime type casing | `theft`, `THEFT`, `Theft` | `Theft` |
| Location casing | `RESIDENCE`, `residence` | `Residence` |
| District values | `"unknown"`, `"N/A"`, mixed numbers | Clean integers |
| Arrested column | 8 variations of true/false | Proper boolean |
| Date formats | Mixed `MM/DD/YYYY` and `YYYY-MM-DD` | Uniform datetime |
| Missing values | 820+ across all columns | 0 |
| ID column | float with nulls | clean integer |

---

## Pipeline Steps

```
Raw Data (1050 rows, 820+ missing values)
        |
1. Explore — shape, types, missing counts, unique values
2. Remove duplicates
3. Standardise Crime_Type — strip, title case, fill nulls
4. Standardise Location — strip, title case, fill nulls
5. Fix District — coerce to numeric, median imputation
6. Fix Arrested — map all variations to boolean
7. Fix Date — parse mixed formats, extract Year/Month/DayOfWeek
8. Fix ID — fill nulls, cast to integer
9. Handle coordinates — median imputation
10. Feature engineering — Year, Month, DayOfWeek columns
        |
Clean Data (1000 rows, 0 missing values)
```

---

## Key Findings from Analysis

After cleaning, the analysis revealed:

- **Theft** is the most common crime (242 cases)
- **Assault** has the highest arrest rate — more arrests than escapes
- **Weekends** are busiest — Saturday (164) and Sunday (154)
- **District 5** is a hotspot with 317 cases — more than double any other
- Overall arrest rate is only **45.3%**

---

## Project Structure

```
data-cleaning-pipeline/
├── generate.py      — generates a realistic messy dataset
├── clean.py         — full 10-step cleaning pipeline
├── analyze.py       — exploratory analysis on clean data
└── .gitignore       — excludes raw and clean CSV files
```

---

## Run It

```bash
git clone https://github.com/samkiva/data-cleaning-pipeline.git
cd data-cleaning-pipeline
pip install pandas numpy

# Generate messy dataset
python3 generate.py

# Clean it
python3 clean.py

# Analyse it
python3 analyze.py
```

---

## Skills Demonstrated

- Duplicate detection and removal
- String standardisation (case normalisation, whitespace stripping)
- Type coercion (mixed strings to numeric, boolean, datetime)
- Missing value strategies (median imputation, domain defaults)
- Feature engineering from datetime columns
- Exploratory data analysis with pandas

---

## Author

**Samuel Kivairu** — [@samkiva](https://github.com/samkiva)  
Statistics & Data Science | University of Nairobi  
Focus: ML Engineering | AI for Africa

