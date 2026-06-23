menu = {
    1: {"nama": "Nasi Goreng", "harga": 15000},
    2: {"nama": "Mie Ayam", "harga": 12000},
    3: {"nama": "Es Teh", "harga": 5000}
}

keranjang = []

def input_angka(pesan):
    while True:
        try:
            return int(input(pesan))
        except ValueError:
            print("Input harus angka!")

def tampilkan_menu():
    print("\n===== DAFTAR MENU =====")

    for kode, item in menu.items():
        print(f"{kode}. {item['nama']:<15} Rp{item['harga']}")

def tambah_pesanan():
    tampilkan_menu()
    kode = input_angka("Pilih kode menu : ")

    if kode in menu:
        jumlah = input_angka("Jumlah pesanan : ")
        if jumlah > 0 and jumlah <= 100:
            pesanan = {
                "nama": menu[kode]["nama"],
                "harga": menu[kode]["harga"],
                "jumlah": jumlah
            }
            keranjang.append(pesanan)
            print("Pesanan berhasil ditambahkan")
        else:
            print("Jumlah harus 1 sampai 100")
    else:
        print("Kode menu tidak ditemukan")


def lihat_keranjang():
    if len(keranjang) == 0:
        print("Keranjang masih kosong")
        return
    print("\n===== KERANJANG =====")
    total = 0

    for item in keranjang:
        subtotal = item["harga"] * item["jumlah"]
        print(
            f"{item['nama']:<15} "
            f"x {item['jumlah']:<3} "
            f"= Rp{subtotal}"
        )
        total += subtotal
    print("Total = Rp", total)


def hitung_total():
    total = 0
    for item in keranjang:
        total += item["harga"] * item["jumlah"]
    return total


def cetak_struk():
    if len(keranjang) == 0:
        print("Belum ada pesanan")
        return
    
    total = hitung_total()
    diskon = 0
    if total >= 50000:
        diskon = total * 0.1
    bayar = total - diskon

    print("\n========================")
    print("         STRUK")
    print("========================")
    print(f"{'Menu':<15} {'Qty':<5} {'Subtotal'}")

    for item in keranjang:
        subtotal = item["harga"] * item["jumlah"]
        print(
            f"{item['nama']:<15} "
            f"{item['jumlah']:<5} "
            f"Rp{subtotal}"
        )

    print(f"\n{'Total':<20} Rp{total}")
    print(f"{'Diskon':<20} Rp{diskon:.0f}")
    print(f"{'Bayar':<20} Rp{bayar:.0f}")


while True:
    print("\n========================")
    print("    APLIKASI KASIR")
    print("========================")
    print("1. Lihat Menu")
    print("2. Tambah Pesanan")
    print("3. Lihat Keranjang")
    print("4. Cetak Struk")
    print("5. Keluar")

    pilihan = input_angka("Pilih menu : ")

    if pilihan == 1:
        tampilkan_menu()
    elif pilihan == 2:
        tambah_pesanan()
    elif pilihan == 3:
        lihat_keranjang()
    elif pilihan == 4:
        cetak_struk()
    elif pilihan == 5:
        print("Program selesai")
        break
    else:
        print("Pilihan tidak valid")