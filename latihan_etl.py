with open("data_sensor.txt", "r") as file_mentah:
    for baris in file_mentah:
        teks_bersih = baris.strip()
        angka_material = float(teks_bersih)
        if angka_material > 0:
            with open("laporan_sensor.txt", "a") as file_mentah:
                file_mentah.write(f"[Sensor] Kuat Tekan: {angka_material:.2f} MPa\n")
        