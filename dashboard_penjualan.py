import pandas as pd
import matplotlib.pyplot as plt

# =====================================================
# MEMBACA DATA CSV
# =====================================================
data = pd.read_csv("data_penjualan.csv", sep=";")

print("=" * 50)
print("LAPORAN PENJUALAN TOKO")
print("=" * 50)

print("\nData Penjualan")
print(data.head())

# =====================================================
# INFORMASI DASAR
# =====================================================
jumlah = data.shape[0]
rata = data["penjualan"].mean()
maksimum = data["penjualan"].max()
minimum = data["penjualan"].min()

print("\nInformasi Penjualan")
print("Jumlah Data        :", jumlah)
print("Rata-rata          : Rp{:,.0f}".format(rata))
print("Penjualan Tertinggi: Rp{:,.0f}".format(maksimum))
print("Penjualan Terendah : Rp{:,.0f}".format(minimum))

# =====================================================
# MENGELOMPOKKAN DATA
# =====================================================
bulan = ["Januari","Februari","Maret","April","Mei","Juni"]

penjualan_bulan = data.groupby("bulan")["penjualan"].sum().reindex(bulan)
penjualan_produk = data.groupby("produk")["penjualan"].sum()
penjualan_kategori = data.groupby("kategori")["penjualan"].sum()

# =====================================================
# MEMBUAT GRAFIK
# =====================================================

plt.figure(figsize=(18,5))

# Grafik Garis
plt.subplot(1,3,1)
plt.plot(
    penjualan_bulan.index,
    penjualan_bulan.values,
    marker="o",
    linewidth=2,
    color="green",
    label="Penjualan"
)
plt.title("Tren Penjualan Bulanan")
plt.xlabel("Bulan")
plt.ylabel("Total Penjualan")
plt.legend()
plt.grid(True)

# Grafik Batang
plt.subplot(1,3,2)
plt.bar(
    penjualan_produk.index,
    penjualan_produk.values,
    color="skyblue",
    label="Produk"
)
plt.title("Total Penjualan per Produk")
plt.xlabel("Produk")
plt.ylabel("Penjualan")
plt.xticks(rotation=20)
plt.legend()

# Grafik Lingkaran
plt.subplot(1,3,3)
plt.pie(
    penjualan_kategori.values,
    labels=penjualan_kategori.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Persentase Penjualan per Kategori")
plt.legend(penjualan_kategori.index)

plt.tight_layout()
plt.show()

# =====================================================
# KESIMPULAN
# =====================================================

bulan_terbaik = penjualan_bulan.idxmax()
produk_terbaik = penjualan_produk.idxmax()
kategori_terbaik = penjualan_kategori.idxmax()

print("\n========== KESIMPULAN ==========")
print(f"1. Penjualan tertinggi terjadi pada bulan {bulan_terbaik}.")
print(f"2. Produk yang paling banyak terjual adalah {produk_terbaik}.")
print(f"3. Kategori dengan kontribusi terbesar adalah {kategori_terbaik}.")
print("4. Data menunjukkan bahwa penjualan toko cukup baik dan mengalami peningkatan selama periode pengamatan.")