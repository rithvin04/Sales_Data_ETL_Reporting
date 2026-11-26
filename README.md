# Sales Data ETL and Reporting Workflow
Independent practice project, created 2026. Synthetic 2025 transactions, INR. Each sale ID represents one order line (one line per order). Revenue is net sales after discount, not profit or recurring revenue.

## Run
Python 3 standard library only: `python build.py`. Generates four regional CSVs and product lookup, cleans them and produces reports. The reference implementation uses SQLite in memory for verification; analysis.sql is for MySQL 8 and has not been run on MySQL.

## Excel Power Query implementation (manual)
1. Data > Get Data > From Text/CSV: import each region separately. Keep sale_date as text initially. Change type using locale: North yyyy-MM-dd, South dd/MM/yyyy (English UK), East MM-dd-yyyy (English US), West yyyy/MM/dd. Alternatively use M Date.FromText([sale_date], [Format="dd/MM/yyyy", Culture="en-GB"]) with respective format for each file. Keep error rows in a separate rejected query.
2. Append the four queries. Trim and capitalize category. Remove duplicate sale_id (duplicates are identical). Filter invalid dates, quantities and discounts; record rejected rows.
3. Import products.csv, merge on product_id using left outer join, expand unit_price and lookup category. Check unmatched products and category mismatches. Add custom column net_sales = [quantity]*[unit_price]*(1-[discount_pct]/100).
4. Close & Load To > Table and Add to Data Model. In Power Pivot create measures Total Sales := SUM(sales[net_sales]), Orders := DISTINCTCOUNT(sales[sale_id]), AOV := DIVIDE([Total Sales],[Orders]). Name table sales. Insert PivotTable from Data Model, region in rows, measures in values. Add monthly trend and category chart.
5. Import clean_sales.csv into MySQL using analysis.sql. Compare regional totals and counts to output/regional_report.csv.

## Power BI (manual)
Import clean_sales.csv, name table sales, set date and numeric types. Create DAX measures as above (use = instead of :=), plus Units = SUM(sales[quantity]). Add cards for Total Sales, Orders, AOV, Units; bar chart region vs Total Sales; line chart sale_date by month vs Total Sales; category bar chart; region/date slicers. Check totals against CSV. Save PBIX locally.

## Google Sheets tracker
Import output/quality_tracker.csv. Add Owner, Review Date, Notes columns; conditional formatting for FAIL. Repeat checks after each refresh. Raw 5024 = 5000 clean + 20 duplicate + 4 invalid. Never silently discard invalid rows.

## SOP
Preserve raw files; validate schema; standardize dates and labels; append; deduplicate; join lookup; quarantine invalid rows; reconcile counts and sales; refresh reports; record review date and exceptions. Stop publishing if reconciliation fails. For real data, check conflicting duplicate IDs and maintain audit logs.

## Interview explanation
I built a practice ETL workflow using four regional sales files with inconsistent date formats and category labels. I standardized them, removed duplicate rows, quarantined invalid records, joined product data and calculated net sales. I reconciled input and output counts and analysed regional performance. The Python reference pipeline is runnable; I am reproducing the workflow in Excel and Power BI using the documented steps. Only claim those tools after completing them.

ETL means extract, transform, load. A join combines matching records using a key; append stacks rows with the same schema. Power Query transforms data; Power Pivot models data and calculates measures. A quality check ensures totals and record counts reconcile. Synthetic data is not evidence of real business performance.
