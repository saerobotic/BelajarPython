import os
os.chdir("D:/")

FILE_INVENTORI = "inventory.txt"

def muat_inventori():
    data = {}
    if os.path.exists(FILE_INVENTORI):
        file = open(FILE_INVENTORI, "r")
        for baris in file.readlines():
            baris = baris.strip()
            if baris:
                bagian = baris.split(",")
                nama = bagian[0]
                jumlah = int(bagian[1])
                harga = int(bagian[2])
                data[nama] = {"jumlah": jumlah, "harga": harga}
        file.close()
    return data

def simpan_inventori(data):
    file = open(FILE_INVENTORI, "w")
    for nama, info in data.items():
        file.write(f"{nama},{info['jumlah']},{info['harga']}\n")
    file.close()

def tampilkan(data):
    print("\n=== INVENTORI ROBOT ===")
    print(f"{'Komponen':<20} {'Jumlah':<10} {'Harga':<10} {'Total'}")
    print("-" * 50)
    total_nilai = 0
    for nama, info in data.items():
        subtotal = info["jumlah"] * info["harga"]
        total_nilai += subtotal
        print(f"{nama:<20} {info['jumlah']:<10} Rp{info['harga']:<8} Rp{subtotal}")
    print("-" * 50)
    print(f"{'TOTAL NILAI':<30} Rp{total_nilai}")
    print("=" * 50)

def tambah_item(data):
    nama = input("Nama komponen: ")
    jumlah = int(input("Jumlah: "))
    harga = int(input("Harga satuan: "))
    
    if nama in data:
        data[nama]["jumlah"] += jumlah
    else:
        data[nama] = {"jumlah": jumlah, "harga": harga}
    
    simpan_inventori(data)
    print(f"✅ {nama} ditambahkan!")

def hapus_item(data):
    nama = input("Hapus komponen: ")
    if nama in data:
        del data[nama]
        simpan_inventori(data)
        print(f"✅ {nama} dihapus!")
    else:
        print(f"❌ {nama} tidak ditemukan!")

def cari_item(data):
    nama = input("Cari komponen: ")
    if nama in data:
        info = data[nama]
        print(f"Found: {nama} | Jumlah: {info['jumlah']} | Harga: Rp{info['harga']}")
    else:
        print(f"❌ {nama} tidak ditemukan!")

# PROGRAM UTAMA
inventori = muat_inventori()

print("=== SISTEM INVENTORI ROBOT ===")

while True:
    print("\n1. Lihat Inventori")
    print("2. Tambah Komponen")
    print("3. Hapus Komponen")
    print("4. Cari Komponen")
    print("5. Keluar")
    
    pilihan = input("Pilih (1-5): ")
    
    if pilihan == "1":
        tampilkan(inventori)
    elif pilihan == "2":
        tambah_item(inventori)
    elif pilihan == "3":
        hapus_item(inventori)
    elif pilihan == "4":
        cari_item(inventori)
    elif pilihan == "5":
        print("Data tersimpan. Sampai jumpa!")
        break
    else:
        print("Pilihan tidak valid!")