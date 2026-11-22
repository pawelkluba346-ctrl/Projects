import board
import adafruit_vl53l0x
from time import sleep

magistrala = board.I2C()
czujnik = adafruit_vl53l0x.VL53L0X(magistrala)

while True:
    odleglosc = czujnik.range
    print("Odleglosc:", odleglosc, "mm")

    if odleglosc < 200:
        print("ALARM")
    elif odleglosc <= 500:
        print("BLISKO")
    else:
        print("DALEKO")

    sleep(0.2)