from gpiozero import LED, AngularServo
from time import sleep

dioda = LED(23)
serwo = AngularServo(24, min_angle=-90, max_angle=90)

while True:
    serwo.angle = -90

    for powtorzenie in range(3):
        dioda.on()
        sleep(1)
        dioda.off()
        sleep(1)

    serwo.angle = 90

    for powtorzenie in range(15):
        dioda.on()
        sleep(0.2)
        dioda.off()
        sleep(0.2)