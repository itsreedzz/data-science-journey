# Data dummy kualitas udara (list of dictionaries)
data_udara = [
    {"tanggal": "2026-12-01", "stasiun": "DKI1", "pm25": 45, "kategori": "Baik"},
    {"tanggal": "2026-12-02", "stasiun": "DKI2", "pm25": 78, "kategori": "Sedang"},
    {"tanggal": "2026-12-03", "stasiun": "DKI1", "pm25": 112, "kategori": "Tidak Sehat"},
    {"tanggal": "2026-12-04", "stasiun": "DKI3", "pm25": 65, "kategori": "Sedang"},
    {"tanggal": "2026-12-05", "stasiun": "DKI2", "pm25": 95, "kategori": "Sedang"},
]

# 1. Loop untuk menghitung berapa hari yang kategorinya "Sedang"
jumlah_sedang = 0
for row in data_udara:
    if row["kategori"] == "Sedang":
        jumlah_sedang += 1

# 2. List comprehension untuk mengambil nama stasiun dengan pm25 > 70
stasiun_pm25_tinggi = [row["stasiun"] for row in data_udara if row["pm25"] > 70]

# 3. Function untuk mengembalikan dictionary hari dengan pm25 paling tinggi
def cari_pm25_tertinggi(data):
    if not data:
        return None
    return max(data, key=lambda row: row["pm25"])

tertinggi = cari_pm25_tertinggi(data_udara)

print("Jumlah hari kategori Sedang:", jumlah_sedang)
print("Stasiun dengan PM2.5 > 70:", stasiun_pm25_tinggi)
print("Hari dengan PM2.5 tertinggi:", tertinggi)
