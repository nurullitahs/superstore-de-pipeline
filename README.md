# End-to-End Retail & Logistics Data Pipeline (Superstore Analytics)

Proyek portofolio Data Engineering yang membangun alur *pipeline* ETL/ELT dari data mentah CSV hingga menjadi tabel analitik siap pakai (*Analytics-Ready*) dengan pendekatan arsitektur **Medallion (Bronze → Silver → Gold)** menggunakan **Python (Pandas/PyArrow)** dan **Google BigQuery**.

## 📌 Latar Belakang & Masalah Data
Data mentah yang terdiri dari tiga file CSV (`customer_data.csv`, `master_data.csv`, dan `order_data.csv`) memiliki beberapa tantangan teknis:
1. **Tanpa *Header*:** Ketiga file CSV tidak memiliki baris nama kolom sehingga memerlukan definisi skema eksplisit saat proses *ingestion*.
2. **Format Mata Uang Kotor:** Kolom `sales`, `profit`, dan `shipping_cost` mengandung simbol `$` dan spasi (contoh: `" $ 140.0 "`) sehingga terbaca sebagai teks (*string*).
3. **Format Tanggal:** Kolom tanggal masih berformat *string* (`MM/DD/YYYY`) yang perlu diubah ke tipe `DATE`.

## 🏗️ Arsitektur Pipeline
```text
Raw CSV (Tanpa Header)
   │
   ▼
Python ETL (`etl_pipeline.py`) ──► Validasi Kualitas Data (Uniqueness, Nulls, Referential Integrity)
   │
   ▼
Silver Layer (Parquet: `silver_customers`, `silver_orders`, `silver_master`)
   │
   ▼
Gold Layer - BigQuery SQL (`02_gold_fact_sales.sql`) ──► Partitioned & Clustered `fact_sales`