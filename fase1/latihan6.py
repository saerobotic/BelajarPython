import os
import time

os.chdir("D:/")

file = open("log_sensor.txt", "w")

for i in range(5):
    suhu = 25 + i
    file.write(f"Detik {i}: Suhu = {suhu}°C\n")
    print(f"Detik {i}: Suhu = {suhu}°C")
    time.sleep(1)

file.close()
print("Log selesai disimpan!")