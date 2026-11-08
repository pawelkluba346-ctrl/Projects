from gpiozero import LED
from time import sleep

dioda = LED(23)

while True:
    dioda.on()
    sleep(1)
    dioda.off()
    sleep(1)