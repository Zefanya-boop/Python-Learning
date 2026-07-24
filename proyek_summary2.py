total_nilai = 0
jumlah_valid = 0

with open("data_hujan_harian.csv", "r")as file_mentah:
    next(file_mentah)

    for baris in file_mentah:
        teks_bersih = baris.strip()
        kolom = teks_bersih.split(",")
        tanggal = kolom[0]
        angka = float(kolom[1])
        if angka > 0:
            total_nilai = total_nilai + angka
            jumlah_valid  = jumlah_valid + 1

rata_rata = total_nilai / jumlah_valid
with open("ringkasan_hujan.txt", "w")as file_hasil:
    file_hasil.write("=== LAPORAN RINGKASAN HUJAN HARIAN ===\n")
    file_hasil.write(f"Jumlah Data Valid : {jumlah_valid} sampel\n")
    file_hasil.write(f"Total Curah Hujan : {total_nilai:.2f} mm\n")
    file_hasil.write(f"Rata-rata Curah : {rata_rata:.2f} mm\n")