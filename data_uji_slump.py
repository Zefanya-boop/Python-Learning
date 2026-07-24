daftar_slump = []

with open("log_uji_slump.txt", "r") as file_mentah_slump:
    for baris in file_mentah_slump:
        teks_rapi = baris.strip()

        if not teks_rapi or teks_rapi.startswith("#") or "Truk_ID" in teks_rapi:
            continue

        kolom = teks_rapi.split(":")

        slump_str = kolom[1].strip()
        Status = kolom[2].strip()

        Nilai_slump = float(slump_str)

        if Status == "Valid" and Nilai_slump > 0:
            daftar_slump.append(Nilai_slump)

jumlah_valid = len(daftar_slump)
total_slump = sum(daftar_slump)
rata_rata = total_slump / jumlah_valid
minimal_slump = min(daftar_slump)
maksimal_slump = max(daftar_slump)

with open("laporan_uji_slump.txt", "w") as file_slump_jadi:
    file_slump_jadi.write("=== LAPORAN UJI SLUMP BETON SEGAR - BATCHING PLANT ===\n")
    file_slump_jadi.write(f"Jumlah Sampel Valid : {jumlah_valid} slump\n")
    file_slump_jadi.write(f"Total Nilai Slump : {total_slump:.2f} mm\n")
    file_slump_jadi.write(f"Rata-rata Slump : {rata_rata:.2f}\n")
    file_slump_jadi.write(f"Slump Minimum : {minimal_slump:.2f}\n")
    file_slump_jadi.write(f"Slump Maximum : {maksimal_slump:.2f}\n")
                          

