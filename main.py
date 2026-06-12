gaji = float(input("Gaji per bulan (Rp): "))
jam_kerja = float(input("Jam kerja per bulan: "))

upah_per_jam = gaji / jam_kerja

nama_barang = input("Nama barang: ")
harga_barang = float(input("Harga barang (Rp): "))

jam_dibutuhkan = harga_barang / upah_per_jam

print("\n=== HASIL ===")
print(f"Upah per jam: Rp{upah_per_jam:,.0f}")
print(f"{nama_barang} membutuhkan {jam_dibutuhkan:.2f} jam kerja")