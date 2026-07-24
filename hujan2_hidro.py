with open("data_hujan.txt", "r") as file_masuk:
    for baris in file_masuk:
        teks_bersih = baris.strip()
        angka_debit = float(teks_bersih)
        if angka_debit > 0:
            with open("laporan_hujan2.txt", "a") as file_masuk:
                file_masuk.write(f"Curah Hujan: {angka_debit:.2f} m3/s\n")