import os
import time
import random
from datetime import datetime

os.chdir("D:/")

FILE_LOG = "sensor_log.txt"

def baca_sensor_suhu():
    return round(random.uniform(20.0, 45.0), 1)

def baca_sensor_jarak():
    return random.randint(2, 200)

def cek_status_suhu(suhu):
    if suhu > 40:
        return "PANAS! Waspada!"
    elif suhu > 30:
        return "Hangat"
    else:
        return "Normal"

def cek_status_jarak(jarak):
    if jarak < 15:
        return "BAHAYA! Berhenti!"
    elif jarak < 30:
        return "Hati-hati, lambatkan"
    else:
        return "Aman, maju"

def simpan_log(data):
    file = open(FILE_LOG, "a")
    for d in data:
        file.write(f"{d['waktu']}, {d['suhu']}, {d['status_suhu']}, {d['jarak']}, {d['status_jarak']}\n")
    file.close()

def tampilkan_summary(data):
    suhu_list = [d['suhu'] for d in data]
    jarak_list = [d['jarak'] for d in data]
    
    print("\n" + "=" * 50)
    print("       SUMMARY PEMBACAAN SENSOR")
    print("=" * 50)
    print(f"Total pembacaan : {len(data)} kali")
    print(f"Suhu min        : {min(suhu_list)}°C")
    print(f"Suhu max        : {max(suhu_list)}°C")
    print(f"Suhu rata-rata  : {sum(suhu_list)/len(suhu_list):.1f}°C")
    print(f"Jarak min       : {min(jarak_list)} cm")
    print(f"Jarak max       : {max(jarak_list)} cm")
    print(f"Jarak rata-rata : {sum(jarak_list)/len(jarak_list):.1f} cm")
    
    bahaya = [d for d in data if d['status_jarak'] == "BAHAYA! Berhenti!"]
    print(f"Kondisi bahaya  : {len(bahaya)} kali")
    print("=" * 50)

# PROGRAM UTAMA
print("=== SIMULASI PEMBACAAN SENSOR ROBOT ===")
jumlah_baca = int(input("Berapa kali pembacaan? "))

data_sensor = []

print("\nMemulai pembacaan...\n")

for i in range(jumlah_baca):
    suhu = baca_sensor_suhu()
    jarak = baca_sensor_jarak()
    status_suhu = cek_status_suhu(suhu)
    status_jarak = cek_status_jarak(jarak)
    waktu = datetime.now().strftime("%H:%M:%S")
    
    data = {
        "waktu": waktu,
        "suhu": suhu,
        "status_suhu": status_suhu,
        "jarak": jarak,
        "status_jarak": status_jarak
    }
    data_sensor.append(data)
    
    print(f"[{waktu}] Suhu: {suhu}°C ({status_suhu}) | Jarak: {jarak}cm ({status_jarak})")
    
    time.sleep(1)

simpan_log(data_sensor)
tampilkan_summary(data_sensor)
print(f"\n📁 Log disimpan ke {FILE_LOG}")