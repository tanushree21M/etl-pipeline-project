# ETL Pipeline — Orders Data Processing

A production-style ETL (Extract, Transform, Load) pipeline built with Python and Pandas.

## What This Project Does

This pipeline processes raw e-commerce orders data through 3 stages:

```
CSV File → EXTRACT → TRANSFORM → LOAD → Summary Reports
```

## Pipeline Stages

### Extract
- Loads raw CSV data
- Shows data shape, columns, and NULL counts

### Transform
- Removes rows with missing customer names
- Fills NULL amounts with 0
- Converts date columns to proper format
- Standardizes city and status fields
- Creates new columns: `order_month`, `amount_category`, `revenue`

### Load
- Saves cleaned data to `output/orders_clean.csv`
- Generates city-wise revenue summary
- Generates product-wise revenue summary

## Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.x | Core language |
| Pandas | Data manipulation |
| CSV | Data source |

## Project Structure

```
etl-pipeline-project/
├── etl_pipeline.py     # Main ETL pipeline code
├── sample_data.csv     # Sample input data (15 orders)
├── output/             # Generated output files
│   ├── orders_clean.csv
│   ├── city_summary.csv
│   └── product_summary.csv
└── README.md
```

## How to Run

```bash
# Install dependency
pip install pandas

# Run the pipeline
python etl_pipeline.py
```

## Sample Output

```
==================================================
ETL PIPELINE STARTED
==================================================
STEP 1: EXTRACT
Total rows loaded : 15
Total columns     : 7

STEP 2: TRANSFORM
NULL customer names removed : 1 rows

STEP 3: LOAD
City-wise Revenue Report:
City       total_orders  total_revenue  avg_order_value
Bangalore             2         147000          47000.0
Delhi                 4          67000          27250.0
Mumbai                5         233000          50000.0
Pune                  3         183000          61000.0

PIPELINE COMPLETED SUCCESSFULLY!
Total Revenue : Rs 630,000
==================================================
```

## Key Concepts Demonstrated

- ETL pipeline design pattern
- Data cleaning and validation
- Handling NULL values
- Data type conversion
- Aggregation and summary reports
- Error handling with try/except
- Modular code with functions

## Author

**Tanushree Mishra**  
Senior Data Engineer | 8+ Years Experience  
Skills: SQL, Python, Snowflake, ETL, Power BI, AWS

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue)](https://linkedin.com/in/your-profile)
