# data awal stok barang
stok_gudang = {
    "Nasi Jinggo": 15,
    "Teh Botol": 10,
    "Kopi": 20,
}

# --- FUNGSI INTEGRASI (MIDDLEWARE) ---
def proses_transaksi(pesanan_json):
    item = pesanan_json.get("item")
    qty = pesanan_json.get("qty")

    print(f"\n[Sistem B] Memproses Integrasi untuk: {item}...")

    # 1. Validasi Keberadaan Barang
    if item not in stok_gudang:
        return {"status": "Gagal", "pesan": f"Item {item} tidak ditemukan!"}

    # 2. Validasi Jumlah (Keamanan Data)
    if qty <= 0:
        return {"status": "Gagal", "pesan": "Jumlah pesanan tidak valid!"}

    # 3. Validasi Ketersediaan Stok
    if stok_gudang[item] >= qty:
        stok_gudang[item] -= qty
        return {
            "status": "Sukses",
            "sisa_stok": stok_gudang[item],
            "pesan": f"Pesanan {item} berhasil disinkronisasi."
        }
    else:
        return {"status": "Gagal", "pesan": f"Stok {item} tidak mencukupi."}


# # --- SIMULASI SISTEM A (PENGIRIM DATA) ---
# def kirim_pesanan(nama_item, jumlah):
#     # Mengemas data dalam format JSON/Dictionary
#     data_json = {"item": nama_item, "qty": jumlah}

#     # Mengirim ke Sistem B dan menerima Respon Balik
#     respon = proses_transaksi(data_json)

#     # Menampilkan hasil di Sistem A
#     print(f"[Sistem A] Respon Diterima: {respon['status']}")
#     print(f"[Sistem A] Detail Pesan: {respon['pesan']}")


# # --- UJI COBA JALANKAN ---
# kirim_pesanan("Nasi Jinggo", 5)   # Skenario Sukses
# kirim_pesanan("Teh Botol", 20)    # Skenario Stok Kurang
# kirim_pesanan("Kopi", 10)         # Skenario Stok Kurang

def kirim_pesanan():
    nama = input("Masukkan nama barang: ")
    jumlah = int(input("Masukkan jumlah: "))

    data_json = {"item": nama, "qty": jumlah}

    respon = proses_transaksi(data_json)

    print(f"[Sistem A] Respon Diterima: {respon['status']}")
    print(f"[Sistem A] Detail Pesan: {respon['pesan']}")


# --- PROGRAM UTAMA ---
while True:
    kirim_pesanan()
    lagi = input("Pesan lagi? (y/n): ")
    if lagi.lower() != "y":
        break
