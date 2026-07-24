daftar_rebound = []

with open("log_hammer_test.txt", "r")as file_hammer:
    for baris in file_hammer:
         teks_rapi =  baris.strip()

         if not teks_rapi or teks_rapi.startswith("#") or "Titik" in teks_rapi:
              continue

         kolom = teks_rapi.split(";")

         Rebound_str = kolom[1].strip()
         Keterangan = kolom[2].strip()

         Nilai_Rebound = float(Rebound_str)

         if Keterangan == "Valid" and Nilai_Rebound > 0:
              daftar_rebound.append(Nilai_Rebound)

jumlah_valid = len(daftar_rebound)
total_rebound = sum(daftar_rebound)
rata_rata = total_rebound / jumlah_valid
rebound_min = min(daftar_rebound)
rebound_max = max(daftar_rebound)

with open("laporan_hammer_test.txt", "w") as file_akhir:
     file_akhir.write("=== LAPORAN UJI HAMMER TEST KOLOM ===\n")
     file_akhir.write(f"Jumlah Sampel Valid : {jumlah_valid} titik\n")
     file_akhir.write(f"Total Nilai Rebound : {total_rebound:.2f}\n")
     file_akhir.write(f"Rata-rata Rebound : {rata_rata:.2f}\n")
     file_akhir.write(f"Rebound Minimum : {rebound_min:.2f}\n")
     file_akhir.write(f"Rebound Maksimum : {rebound_max:.2f}\n")
     
                      