total_nilai = 0
jumlah_valid = 0

with open("log_uji_beton.csv", "r") as file_masuk:
    for baris in file_masuk:
        teks_bersih = baris.strip()
        kolom = teks_bersih.split(",")
        tanggal = kolom[0]
        angka = float(kolom[1])
        if angka > 0:
         total_nilai = total_nilai + angka
        jumlah_valid = jumlah_valid + 1

rata_rata = total_nilai / jumlah_valid
with open("ringkasan_beton.txt", "w") as file_keluar:
    file_keluar.write("=== LAPORAN RINGKASAN UJI BETON ===\n")
    file_keluar.write(f"Jumlah Data Valid : {jumlah_valid} sampel\n")
    file_keluar.write(f"Total Kuat Tekan : {total_nilai:.2f} MPa\n")
    file_keluar.write(f"Rata-rata Tekan : {rata_rata:.2f} MPa\n")