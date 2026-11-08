
from gpiozero import LED
from time import sleep

dioda = LED(23)
czas = 0.2

while True:
    dioda.on()
    sleep(czas)
    dioda.off()
    sleep(czas)

