ph_air = []

with open("log_kualitas_air.csv", "r") as file_pH_air_:
    for baris in file_pH_air_:
        teks_rapi = baris.strip()

        if not teks_rapi or teks_rapi.startswith("#") or "Station_ID" in teks_rapi:
            continue

        kolom = teks_rapi.split(",")

        ph_banyu = kolom[2].strip()
        Sikon_sensor = kolom [3].strip().upper()

        try:
            Nilai_pH_Air = float(ph_banyu)
        except ValueError:
            continue

        if Sikon_sensor == "OK" and 0 <= Nilai_pH_Air <= 14:
            ph_air.append(Nilai_pH_Air)

Jumlah_Data_Valid = len(ph_air)
Total_pH = sum(ph_air)
Rata_rata_pH = Total_pH / Jumlah_Data_Valid
pH_minimum = min(ph_air)
pH_maksimum = max(ph_air)

with open("Data_pH_Air_Final.txt", "w")as file_pH_jadi:
    file_pH_jadi.write("=== LAPORAN pH AIR SUNGAI ===\n")
    file_pH_jadi.write(f"Jumlah Sampel Data Valid : {Jumlah_Data_Valid}\n")
    file_pH_jadi.write(f"Rata-rata pH : {Rata_rata_pH:.2f}\n")
    file_pH_jadi.write(f"pH Minimum : {pH_minimum:.2f}\n")
    file_pH_jadi.write(f"pH Maksimum : {pH_maksimum:.2f}\n")


