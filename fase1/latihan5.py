def tampilkan_profil(profil):
    print("=== Profil ===")
    print("Nama:", profil["nama"])
    print("Umur:", profil["umur"])
    print("Kota:", profil["kota"])
    print("================")

orang1 = {"nama": "Budi", "umur": 20, "kota": "Jakarta"}
orang2 = {"nama": "Ani", "umur": 18, "kota": "Bandung"}

tampilkan_profil(orang1)
tampilkan_profil(orang2)