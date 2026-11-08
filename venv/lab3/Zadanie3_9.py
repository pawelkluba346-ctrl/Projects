from gpiozero import AngularServo
from time import sleep

serwo = AngularServo(24, min_angle=-90, max_angle=90)

while True:
    serwo.angle = -90
    sleep(1)
    serwo.angle = 0
    sleep(1)
    serwo.angle = 90
    sleep(1)