import random

def tebak_angka():
    angka_rahasia = random.randint(1, 100)
    percobaan = 0
    maks_percobaan = 7
    riwayat = []
    
    print("\n🎮 GAME TEBAK ANGKA")
    print(f"Saya menyimpan angka 1-100")
    print(f"Kamu punya {maks_percobaan} kesempatan\n")
    
    while percobaan < maks_percobaan:
        percobaan += 1
        sisa = maks_percobaan - percobaan + 1
        
        try:
            tebakan = int(input(f"Percobaan {percobaan}/{maks_percobaan} — Tebakan: "))
        except ValueError:
            print("❌ Masukkan angka!")
            percobaan -= 1
            continue
        
        if tebakan < 1 or tebakan > 100:
            print("❌ Angka harus 1-100!")
            percobaan -= 1
            continue
        
        riwayat.append(tebakan)
        
        if tebakan == angka_rahasia:
            print(f"\n🎉 BENAR! Angkanya {angka_rahasia}")
            print(f"Kamu tembak dalam {percobaan} kali")
            print(f"Riwayat: {riwayat}")
            return True
        elif tebakan < angka_rahasia:
            print(f"⬆️ Terlalu kecil! (sisa {sisa} kesempatan)")
        else:
            print(f"⬇️ Terlalu besar! (sisa {sisa} kesempatan)")
    
    print(f"\n💔 KALAH! Angkanya {angka_rahasia}")
    print(f"Riwayat tebakan: {riwayat}")
    return False

# PROGRAM UTAMA
skor_menang = 0
skor_kalah = 0

print("=== TEBAK ANGKA — VERSI ROBOT ===")
print("Robot menyimpan angka, kamu harus menebak!")

while True:
    if tebak_angka():
        skor_menang += 1
    else:
        skor_kalah += 1
    
    print(f"\n📊 Skor: Menang {skor_menang} | Kalah {skor_kalah}")
    
    main_lagi = input("\nMain lagi? (y/n): ")
    if main_lagi != 'y':
        print(f"\nFinal skor: {skor_menang} menang, {skor_kalah} kalah")
        print("Sampai jumpa! 🤖")
        break