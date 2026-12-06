import mediapipe as mp

opcje = mp.tasks.vision.HandLandmarkerOptions(
    base_options=mp.tasks.BaseOptions(
        model_asset_path="hand_landmarker.task"
    ),
    running_mode=mp.tasks.vision.RunningMode.IMAGE,
    num_hands=1,
    min_hand_detection_confidence=0.3
)

with mp.tasks.vision.HandLandmarker.create_from_options(opcje) as detektor:
    obraz = mp.Image.create_from_file("photo.jpg")
    wynik = detektor.detect(obraz)

    if wynik.hand_landmarks:
        punkty = wynik.hand_landmarks[0]

        wskazujacy = punkty[8].y < punkty[6].y
        srodkowy = punkty[12].y < punkty[10].y

        print("Palec wskazujacy:",
              "wyprostowany" if wskazujacy else "zgiety")
        print("Palec srodkowy:",
              "wyprostowany" if srodkowy else "zgiety")

        pozostale_zgiete = all(
            abs(punkty[koniec].y - punkty[0].y)
            < abs(punkty[staw].y - punkty[0].y)
            for koniec, staw in ((8, 6), (12, 10), (16, 14), (20, 18))
        )

        if pozostale_zgiete and punkty[4].y < punkty[2].y:
            print("OK - kciuk w gore")
        elif pozostale_zgiete and punkty[4].y > punkty[2].y:
            print("NIE OK - kciuk w dol")
        else:
            print("Brak gestu kciuka")
    else:
        print("Nie wykryto dloni")