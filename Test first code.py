print("Halo magelang!, otw jadi Data Engineer nih, semangat belajar pythonnya yaa!")

nama_item = "Paket Data Premium"
harga_usd = 25.00
jumlah_pembelian = 10
apakah_sukses = True

total_idr = harga_usd * jumlah_pembelian * 18000

print("=== LIST OF TRANSACTIONS AMOUNT ===")
print("Nama Produk :", nama_item)
print("Total Pendapatan Bersih: Rp", total_idr)

print("=== PROSES FILTER DATA PIPELINE ===")


def jalankan_pipeline_transaksi(list_harga):
    with open("laporan_bersih.txt", "w") as file_kamu:
        file_kamu.write("=== LAPORAN TRANSAKSI BERSIH ===\n")

    for harga in list_harga:
        if harga > 0:
            tax = harga * 0.1
            final_amount = harga + tax
            
            with open("laporan_bersih.txt", "a") as file_kamu:
                file_kamu.write(f"Final Amount (Tax Included): ${final_amount}\n")
                
            print(f"Data ${final_amount} sukses disimpan ke file!")

transaksi_klien_a = [100.00, -25.00, 50.00, 0.00, 75.00, -5.00]
transaksi_klien_b = [50.00, 200.00, -10.00]
transaksi_klien_c = [10.00, 0.00, 75.00]
transaksi_klien_d = [1000.00, -500.00]

jalankan_pipeline_transaksi(transaksi_klien_d)
