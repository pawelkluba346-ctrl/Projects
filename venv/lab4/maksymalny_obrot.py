from mpu6050 import mpu6050
from time import monotonic, sleep

czujnik = mpu6050(0x68)

maksimum_x = 0
maksimum_y = 0
maksimum_z = 0

print("Obracaj czujnikiem przez 10 sekund.")
czas_startu = monotonic()

while monotonic() - czas_startu < 10:
    obrot = czujnik.get_gyro_data()

    maksimum_x = max(maksimum_x, abs(obrot["x"]))
    maksimum_y = max(maksimum_y, abs(obrot["y"]))
    maksimum_z = max(maksimum_z, abs(obrot["z"]))

    sleep(0.01)

print("Maksymalna predkosc obrotowa:")
print(f"X: {maksimum_x:.2f} stopni/s")
print(f"Y: {maksimum_y:.2f} stopni/s")
print(f"Z: {maksimum_z:.2f} stopni/s")