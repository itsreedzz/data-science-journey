# Data Science Journey

Dokumentasi latihan bertahap untuk memperkuat fondasi Python, visualisasi data, dan SQL sebelum serta sepanjang pengerjaan project analisis data dunia nyata (*Phase 1 & Phase 2*).

## Struktur Repository

- `01-python-fundamentals/latihan_dasar.py` — Review `list`, `dict`, `for loop`, `function`, dan *list comprehension* menggunakan data simulasi kualitas udara.
- `02-numpy-pandas/01_numpy_basics.ipynb` — Operasi array 1D/2D, filtering, dan statistik deskriptif dasar dengan NumPy.
- `02-numpy-pandas/02_pandas_basics.ipynb` — Inspeksi `DataFrame`, penanganan duplikat & *missing values*, konversi tanggal, filtering, `groupby`, dan `value_counts`.
- `03-visualization/01_charts_basics.ipynb` — Pembuatan *bar chart*, *line chart*, *boxplot*, *heatmap* korelasi, *countplot*, dan histogram dengan Matplotlib & Seaborn.
- `04-sql-basics/01_core_sql.ipynb` — Latihan inti SQL (`SELECT`, `GROUP BY`/`HAVING`, `CASE WHEN`, `LEFT JOIN`, `CTE`, dan *Window Functions*) menggunakan SQLite (`sqlite3`) dan dataset bersih `jakarta-air-quality-eda`.

## Tools

Python · NumPy · Pandas · Matplotlib · Seaborn · SQL (SQLite) · Jupyter Notebook

## Cara Menjalankan di Lokal

```bash
python -m venv .venv
# Windows (CMD): .venv\Scripts\activate
# Windows (PowerShell): .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

> **Catatan:** Notebook di `04-sql-basics/` membaca `ispu_dki_cleaned.csv` dari repository `jakarta-air-quality-eda`, jadi pastikan kedua folder repo berada dalam satu folder induk yang sama jika ingin dijalankan ulang.