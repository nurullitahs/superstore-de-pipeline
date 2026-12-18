# End-to-End Retail & Logistics Data Pipeline (Superstore Analytics)

A **Data Engineering** portfolio project that builds an automated ETL/ELT data pipeline, transforming raw, unstructured CSV files into an analytics-ready **Data Warehouse** using the **Medallion Architecture (Bronze → Silver → Gold)** with Python and Google BigQuery.

---

## 🎯 Problem Statement
The raw transactional dataset consists of 3 separate CSV files (`customer_data.csv`, `order_data.csv`, and `master_data.csv`) with several data quality challenges:
1. **No Headers:** The CSV files lack header rows, requiring explicit schema definitions during ingestion.
2. **Dirty Currency Formats:** Financial columns (`sales`, `profit`, `shipping_cost`) are stored as strings containing currency symbols and whitespace (e.g., `" $ 140.0 "`).
3. **String Date Formats:** Date columns are formatted as `MM/DD/YYYY` strings instead of proper `DATE` data types.

---

## 🏗️ Pipeline Architecture
```text
Raw CSV (Local / GCS) 
   │
   ▼  (Python: Pandas Ingestion, Cleaning & DQ Checks)
Silver Layer (Parquet Files) 
   │
   ▼  (BigQuery Load & SQL Transformation)
Gold Layer (Star Schema: Partitioned & Clustered Fact/Dim Tables)
```

---

## 🛠️ Tech Stack
- **Programming Language:** Python 3.x (Pandas, PyArrow)
- **Data Warehouse:** Google BigQuery
- **Storage Format:** Apache Parquet (optimized for size and read performance)
- **Methodology:** Medallion Architecture & Star Schema Modeling

---

## 📂 Repository Structure
```text
superstore-de-pipeline/
├── data/                   # Place the 3 raw CSV files here
├── output/                 # Cleaned Parquet output files (Silver Layer)
├── scripts/
│   └── etl_pipeline.py     # Python script for cleaning, DQ checks & Parquet export
├── sql/
│   └── 02_gold_fact_sales.sql  # BigQuery query to build the Gold Layer table
└── README.md               # Project documentation
```

---

## 🚀 How to Run the Pipeline Locally
1. Clone this repository:
   ```bash
   git clone [https://github.com/nurullitahs/superstore-de-pipeline.git](https://github.com/nurullitahs/superstore-de-pipeline.git)
   cd superstore-de-pipeline
   ```
2. Install the required dependencies:
   ```bash
   pip install pandas pyarrow
   ```
3. Ensure the three CSV files are placed inside the `data/` folder, then run the ETL script:
   ```bash
   python scripts/etl_pipeline.py
   ```
4. The cleaned `.parquet` output files will be automatically saved in the `output/` folder, ready to be uploaded to Google Cloud Storage (GCS) or BigQuery.

---

## 📊 Validation & Optimization Results
| Metric | Value | Technical Notes |
| :--- | :--- | :--- |
| **Total Records Processed** | 9,997 rows / table | 100% match across tables after join |
| **Null Values (Post-ETL)** | 0 | Passed data quality checks & `SAFE_CAST` |
| **Query Optimization** | Partitioning & Clustering | `fact_sales` is partitioned by `order_date` and clustered by `region` and `product_category` to reduce bytes scanned and query costs in BigQuery |

---

## 👤 Contributor
Created by **Nurullita Hidayah** — *Aspiring Data Engineer*
[LinkedIn](https://www.linkedin.com/in/nurullitahs/) | [GitHub](https://github.com/nurullitahs/)
