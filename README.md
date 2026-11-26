# Sales Data ETL and Reporting Workflow

## Project Overview

An independent data analytics project that demonstrates a repeatable ETL (Extract, Transform, Load) workflow for consolidating regional sales data, improving data quality, and generating business reports.

The project uses synthetic 2025 sales transactions from four regions: North, South, East and West. All monetary values are in INR. Each sale ID represents one order with one order line.

## Business Objectives

- Consolidate sales data from multiple regional sources.
- Standardize inconsistent date formats and category labels.
- Identify duplicate and invalid records.
- Enrich transactions with product master data.
- Track regional sales performance and operational KPIs.
- Document a repeatable reporting workflow.

## Tools and Technologies

| Tool | Purpose | Status |
|---|---|---|
| Python | Reference ETL pipeline | Implemented |
| SQLite | Data loading and reporting verification | Implemented |
| MySQL 8 | Business analysis queries | Scripts prepared; execution pending |
| Excel Power Query | Data transformation | Planned |
| Excel Power Pivot | Data modeling and reporting | Planned |
| Power BI | Interactive dashboard | Planned |
| Google Sheets | Data quality tracker | CSV ready for import |

## ETL Workflow

```mermaid
flowchart TD
    A[Four regional CSV files] --> B[Extract and consolidate]
    B --> C[Standardize dates and category labels]
    C --> D[Remove duplicate sale IDs]
    D --> E[Join product master and validate records]
    E --> F[Clean sales data]
    E --> G[Rejected records log]
    F --> H[SQLite verification and regional reports]
    H --> I[Data quality tracker]
    F --> J[Planned Excel and Power BI reporting]
```

## Dataset and Data Quality

The synthetic dataset includes sale ID, sale date, region, product ID, category, quantity and discount percentage. Product master data supplies unit prices and standardized categories.

| Data quality metric | Records |
|---|---:|
| Raw sales records | 5,024 |
| Duplicate records removed | 20 |
| Invalid records rejected | 4 |
| Valid sales records | 5,000 |

The pipeline parses region-specific date formats, trims and standardizes category labels, checks product IDs, validates quantities and discounts, and records rejected transactions. The four rejected records in this dataset have missing dates.

Record reconciliation: **5,024 = 5,000 + 20 + 4**.

## Key Performance Indicators

| KPI | Result |
|---|---:|
| Total net sales | ₹173,366,500 |
| Total orders | 5,000 |
| Units sold | 22,489 |
| Average order value | ₹34,673.30 |

Net sales = Quantity × Unit Price × (1 − Discount Percentage / 100).

Net sales represent sales after discounts, not profit or recurring revenue.

## Regional Sales Analysis

| Region | Orders | Units | Net Sales (INR) | Average Order Value (INR) |
|---|---:|---:|---:|---:|
| East | 1,250 | 5,603 | 43,522,750 | 34,818.20 |
| South | 1,250 | 5,684 | 43,468,600 | 34,774.88 |
| North | 1,250 | 5,636 | 43,278,050 | 34,622.44 |
| West | 1,250 | 5,566 | 43,097,100 | 34,477.68 |

East has the highest net sales and average order value, while South has the highest unit volume. All four regions have equal order counts by dataset design. Differences in sales can be investigated through product mix, quantities and discounts. These findings describe synthetic data only.

## Repository Structure

```text
.
├── raw/
│   ├── North.csv
│   ├── South.csv
│   ├── East.csv
│   ├── West.csv
│   └── products.csv
├── output/
│   ├── clean_sales.csv
│   ├── rejected.csv
│   ├── regional_report.csv
│   └── quality_tracker.csv
├── build.py
├── analysis.sql
└── README.md
```

## Getting Started

Requires Python 3. No third-party Python packages are required.

From the directory containing `build.py`, run:

```bash
python build.py
```

The script regenerates the synthetic input files using a fixed random seed, executes the reference ETL pipeline, loads valid records into an in-memory SQLite database, and writes reports to `output/`. Running it overwrites the generated CSV files.

For MySQL 8, run the table creation statement in `analysis.sql`, import `output/clean_sales.csv` into the sales table, and then execute the remaining queries. The script includes regional, monthly and category analysis, a CTE, a window function and validation queries. MySQL execution has not yet been tested.

## Excel and Power BI Reporting Guide

For Excel, import the four regional files into Power Query, parse dates using their respective formats, append the queries, standardize categories, remove identical duplicates, and merge the product lookup. Separate invalid records before loading the clean table into the Data Model. Create Power Pivot measures and regional PivotTables.

For Power BI, import `output/clean_sales.csv`, name the table `sales`, and configure date and numeric data types. Suggested DAX measures:

```dax
Total Sales = SUM(sales[net_sales])
Orders = DISTINCTCOUNT(sales[sale_id])
AOV = DIVIDE([Total Sales], [Orders])
Units = SUM(sales[quantity])
```

Suggested visuals: KPI cards, regional and category bar charts, monthly sales trends, and region/date slicers. Compare report totals against the generated CSV reports.

For Google Sheets, import `output/quality_tracker.csv`, add review owner, date and notes columns, and highlight failed checks using conditional formatting.

## Standard Operating Procedure

1. Preserve original source files and validate schemas.
2. Standardize dates and category labels.
3. Consolidate regional data and remove identical duplicates.
4. Join product master data and quarantine invalid records.
5. Reconcile input and output counts and verify sales calculations.
6. Refresh reports and document exceptions.
7. Stop publishing when validation fails.

## Implementation Status

- [x] Synthetic data generation
- [x] Python reference ETL pipeline
- [x] SQLite regional reporting
- [x] Rejected records log and quality tracker CSV
- [x] MySQL analysis scripts prepared
- [ ] MySQL execution testing
- [ ] Excel Power Query and Power Pivot reports
- [ ] Power BI dashboard (.pbix)
- [ ] Google Sheets tracker configuration

## Limitations and Future Improvements

The reference pipeline is designed for a controlled synthetic dataset. Its raw-row tracker uses a fixed expected count rather than independently counting source rows. Future improvements include dynamic source reconciliation, schema validation, conflicting duplicate detection, full rejected-row audit logs and automated reporting refreshes.

## Author

Rithvin Raj Dyavathi — [GitHub](https://github.com/rithvin04)

Independent practice project created in 2026 using synthetic 2025 sales data.
