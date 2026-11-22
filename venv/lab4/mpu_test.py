from mpu6050 import mpu6050
from time import sleep

czujnik = mpu6050(0x68)

while True:
    przyspieszenie = czujnik.get_accel_data()
    predkosc_obrotowa = czujnik.get_gyro_data()

    print("Akcelerometr [m/s²]:")
    print(f"X: {przyspieszenie['x']:.2f}")
    print(f"Y: {przyspieszenie['y']:.2f}")
    print(f"Z: {przyspieszenie['z']:.2f}")

    print("Zyroskop [stopnie/s]:")
    print(f"X: {predkosc_obrotowa['x']:.2f}")
    print(f"Y: {predkosc_obrotowa['y']:.2f}")
    print(f"Z: {predkosc_obrotowa['z']:.2f}")

    print("----------------")
    sleep(0.5)