# End-to-End Retail & Logistics Data Pipeline (Superstore Analytics)

Proyek portofolio **Data Engineering** yang membangun *data pipeline* otomatis (ETL/ELT) dari data mentah CSV yang belum terstruktur hingga menjadi *Data Warehouse* siap pakai (*Analytics-Ready*) dengan arsitektur **Medallion (Bronze → Silver → Gold)** menggunakan Python dan Google BigQuery.

---

## 🎯 Latar Belakang Masalah
Data transaksi mentah yang diterima terdiri dari 3 file terpisah (`customer_data.csv`, `order_data.csv`, dan `master_data.csv`) dengan beberapa tantangan kualitas data:
1. **Tanpa Header:** File CSV tidak memiliki baris *header* sehingga memerlukan definisi skema eksplisit saat *ingestion*.
2. **Format Mata Uang Kotor:** Kolom finansial (`sales`, `profit`, `shipping_cost`) tersimpan sebagai string dengan simbol dan spasi (contoh: `" $ 140.0 "`).
3. **Format Tanggal String:** Kolom tanggal berformat `MM/DD/YYYY` dan belum menggunakan tipe data `DATE`.

---

## 🏗️ Arsitektur Pipeline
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
* **Bahasa Pemrograman:** Python 3.x (Pandas, PyArrow)
* **Data Warehouse:** Google BigQuery
* **Format Penyimpanan:** Apache Parquet (optimasi ukuran & kecepatan baca)
* **Metodologi:** Medallion Architecture & Star Schema Modeling

---

## 📂 Struktur Repositori
```text
superstore-de-pipeline/
├── data/                   # Letakkan 3 file CSV mentah di sini
├── output/                 # Hasil file Parquet (Silver Layer)
├── scripts/
│   └── etl_pipeline.py     # Script Python untuk cleaning, DQ checks & export Parquet
├── sql/
│   └── 02_gold_fact_sales.sql  # Query BigQuery untuk membuat tabel Gold Layer
└── README.md               # Dokumentasi proyek
```

---

## 🚀 Cara Menjalankan Pipeline Secara Lokal
1. Clone repositori ini:
   ```bash
   git clone https://github.com/username/superstore-de-pipeline.git
   cd superstore-de-pipeline
   ```
2. Install *dependencies* yang dibutuhkan:
   ```bash
   pip install pandas pyarrow
   ```
3. Pastikan ketiga file CSV berada di dalam folder `data/`, lalu jalankan skrip ETL:
   ```bash
   python scripts/etl_pipeline.py
   ```
4. File output berformat `.parquet` yang sudah bersih akan otomatis tersimpan di folder `output/` dan siap di-upload ke Google Cloud Storage (GCS) atau BigQuery.

---

## 📊 Hasil Validasi & Optimasi
| Metric | Nilai | Keterangan Teknis |
| :--- | :--- | :--- |
| **Total Records Processed** | 9.997 baris / tabel | 100% *match* antar tabel setelah join |
| **Null Values (Post-ETL)** | 0 | Lolos pengecekan kualitas data & `SAFE_CAST` |
| **Query Optimization** | Partitioning & Clustering | `fact_sales` dipartisi berdasarkan `order_date` dan di-cluster berdasarkan `region`, `product_category` untuk menekan biaya *bytes scanned* di BigQuery |

---

## 👤 Kontributor
Dibuat oleh **[Nurullita Hidayah]** — *Aspiring Data Engineer*
[LinkedIn](https://www.linkedin.com/in/nurullitahs/) | [GitHub](https://github.com/nurullitahs/)
