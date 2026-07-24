total_defleksi = 0
jumlah_valid = 0
min_defleksi = None
max_defleksi = None

with open("log_uji_defleksi_beton.txt", "r")as file_masuk:
    for baris in file_masuk:
        teks_bersih = baris.strip()

        if not teks_bersih or teks_bersih.startswith("#") or "Beban_kN" in teks_bersih:
            continue

        kolom = teks_bersih.split("|")

        defleksi_str = kolom[1].strip()
        status = kolom[2].strip()

        defleksi = float(defleksi_str)

        if status == "Valid" and defleksi > 0:
            total_defleksi = total_defleksi + defleksi
            jumlah_valid = jumlah_valid + 1

            if min_defleksi is None or defleksi < min_defleksi:
                min_defleksi= defleksi
            if max_defleksi is None or defleksi > max_defleksi:
                max_defleksi = defleksi

rata_rata = total_defleksi / jumlah_valid
delta_defleksi = max_defleksi - min_defleksi

with open("laporan_defleksi_balok.txt", "w") as file_hasil:
    file_hasil.write(f"=== LAPORAN UJI DEFLEKSI BALOK BETON ===\n")
    file_hasil.write(f"Jumlah Sampel Valid : {jumlah_valid} data\n")
    file_hasil.write(f"Defleksi Minimum : {min_defleksi:.2f}mm\n")
    file_hasil.write(f"Defleksi Maksimum : {max_defleksi:.2f}mm\n")
    file_hasil.write(f"Selisih Defleksi : {delta_defleksi:.2f}mm\n")
    file_hasil.write(f"Rata-rata Defleksi : {rata_rata:.2f}mm\n")
                     


                                                    
