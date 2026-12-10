# SOAL 1
daftar_produk = {
    "Gitar Stratocaster Red": 13000,
    "Ampli Marshall": 20000,
    "Kak Zaidan Gaming": 7000,
    "Paket Umroh Bersama Mas Adya": 25000
}

print("===== SELAMAT DATANG DI TOKO SLIPKNOT =====")

for nama in daftar_produk:
    print(nama, "- Rp", daftar_produk[nama])

keranjang = []

while True:
    print("\n1. Tambah barang")
    print("2. Selesaikan belanja")
    pilihan = input("Masukkan pilihan: ")

    if pilihan == "1":
        nama = input("Masukkan nama produk: ")

        if nama in daftar_produk:
            jumlah = int(input("Masukkan jumlah: "))

            if jumlah > 0:
                keranjang.append([nama, jumlah])
                print("Produk berhasil ditambahkan ke keranjang!")
            else:
                print("Jumlah pembelian tidak valid.")
        else:
            print("Produk tidak ditemukan.")

    elif pilihan == "2":
        if len(keranjang) > 0:
            break
        else:
            print("Keranjang masih kosong.")

    else:
        print("Pilihan menu tidak valid.")

# Proses perhitungan total
subtotal = 0

for barang in keranjang:
    harga = daftar_produk[barang[0]]
    subtotal += harga * barang[1]

ppn = int(subtotal * 11 / 100)
ongkir = 15000
total_bayar = subtotal + ppn + ongkir

print("\n===== NOTA PEMBELIAN =====")

for barang in keranjang:
    total_item = daftar_produk[barang[0]] * barang[1]
    print(f"{barang[0]} x{barang[1]} = Rp{total_item}")

print("-----------------------------")
print(f"Subtotal  : Rp{subtotal}")
print(f"PPN 11%   : Rp{ppn}")
print(f"Ongkir    : Rp{ongkir}")
print("-----------------------------")
print(f"Total     : Rp{total_bayar}")
print("Terima kasih sudah berbelanja!")


# SOAL 2
angka = [5, 11, 7, 15, 21]
target = 20

panjang = len(angka)
ditemukan = False

for i in range(panjang):
    for j in range(i + 1, panjang):
        hasil_jumlah = angka[i] + angka[j]

        if hasil_jumlah == target:
            print(f"Pasangan angka {target} ditemukan pada index {i} dan {j}")
            ditemukan = True
            break

    if ditemukan:
        break

if ditemukan == False:
    print("Tidak ada pasangan angka yang sesuai dengan target.")


    # SOAL 3
maksimal_hari = 14

jumlah_hari = int(input("Berapa hari ingin melakukan latihan (1-14)? "))

if 1 <= jumlah_hari <= maksimal_hari:

    for hari in range(1, jumlah_hari + 1):

        for sesi in range(1, 6):
            print(f"Latihan hari ke-{hari}, sesi ke-{sesi}")

        print(f"Latihan hari ke-{hari} telah selesai!")

        if hari == 7:
            print("Selamat! Kamu sudah mencapai setengah perjalanan!")

        if hari == 14:
            print("Selamat! Seluruh latihan berhasil diselesaikan!")

else:
    print("Input tidak sesuai. Masukkan jumlah hari dari 1 sampai 14.")