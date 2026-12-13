from picamera2 import Picamera2
from ultralytics import YOLO
import cv2
import time

model = YOLO("yolo11n.pt")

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
        wyniki = model(klatka, conf=0.7, verbose=False)

        liczba_osob = 0

        for obiekt in wyniki[0].boxes:
            nazwa = model.names[int(obiekt.cls[0])]
            if nazwa == "person":
                liczba_osob += 1

        print(f"Liczba osob: {liczba_osob}")

        obraz = wyniki[0].plot()

        cv2.putText(
            obraz,
            f"Liczba osob: {liczba_osob}",
            (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

        cv2.imshow("YOLO - licznik osob", obraz)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:
    kamera.stop()
    kamera.close()
    cv2.destroyAllWindows()