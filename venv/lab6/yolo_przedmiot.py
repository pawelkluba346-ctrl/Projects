from picamera2 import Picamera2
from ultralytics import YOLO
import cv2
import time

model = YOLO("yolo11n.pt")
szukany_obiekt = "bottle"

kamera = Picamera2()
konfiguracja = kamera.create_preview_configuration(
    main={"size": (640, 480), "format": "RGB888"}
)
kamera.configure(konfiguracja)

try:
    kamera.start()
    time.sleep(2)

    while True:
        klatka = kamera.capture_array()
        wyniki = model(klatka, conf=0.5, verbose=False)

        for obiekt in wyniki[0].boxes:
            nazwa = model.names[int(obiekt.cls[0])]
            if nazwa == szukany_obiekt:
                print("OBJECT DETECTED")
                break

        obraz = wyniki[0].plot()
        cv2.imshow("YOLO - wybrany przedmiot", obraz)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:
    kamera.stop()
    kamera.close()
    cv2.destroyAllWindows()