import board
import adafruit_vl53l0x
from mpu6050 import mpu6050
from math import sqrt
from time import sleep

magistrala = board.I2C()
czujnik_odleglosci = adafruit_vl53l0x.VL53L0X(magistrala)
czujnik_ruchu = mpu6050(0x68)

prog_ruchu = 12
prog_odleglosci = 300

while True:
    przyspieszenie = czujnik_ruchu.get_accel_data()
    odleglosc = czujnik_odleglosci.range

    wartosc = sqrt(
        przyspieszenie["x"]**2
        + przyspieszenie["y"]**2
        + przyspieszenie["z"]**2
    )

    print(f"Przyspieszenie: {wartosc:.2f} m/s²")
    print(f"Odleglosc: {odleglosc} mm")

    if wartosc > prog_ruchu and odleglosc < prog_odleglosci:
        print("ALARM")
    else:
        print("OK")

    print("----------------")
    sleep(0.1)