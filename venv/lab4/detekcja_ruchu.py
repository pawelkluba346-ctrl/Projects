from mpu6050 import mpu6050
from math import sqrt
from time import sleep

czujnik = mpu6050(0x68)
prog_ruchu = 12

while True:
    przyspieszenie = czujnik.get_accel_data()

    wartosc = sqrt(
        przyspieszenie["x"]**2
        + przyspieszenie["y"]**2
        + przyspieszenie["z"]**2
    )

    print(f"Przyspieszenie: {wartosc:.2f} m/s²")

    if wartosc > prog_ruchu:
        print("WYKRYTO RUCH!")

    sleep(0.1)