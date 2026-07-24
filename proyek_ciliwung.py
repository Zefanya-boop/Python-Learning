total_nilai = 0
jumlah_valid = 0

with open("data_sungai_ciliwung.csv", "r")as file_mentah_ciliwung:
    next(file_mentah_ciliwung)
    for baris in file_mentah_ciliwung:
        teks_bersih = baris.strip()
        kolom = teks_bersih.split(",")
        tanggal = kolom[0]
        angka = float(kolom[1])
        if angka > 0:
            total_nilai = total_nilai + angka
            jumlah_valid = jumlah_valid + 1

rata_rata = total_nilai / jumlah_valid
with open("data_jadi_sungai_ciliwung.txt", "w")as file_jadi_ciliwung:
    file_jadi_ciliwung.write(f"=== LAPORAN DEBIT SUNGAI CILIWUNG ===\n")
    file_jadi_ciliwung.write(f"Jumlah Data Valid : {jumlah_valid}sampel\n")
    file_jadi_ciliwung.write(f"Total Debit Sungai : {total_nilai:.2f}m3s\n")
    file_jadi_ciliwung.write(f"Rata-rata Debit : {rata_rata:.2f}m3s\n")
    
    
                                              
                             
