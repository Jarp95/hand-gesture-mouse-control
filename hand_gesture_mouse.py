import cv2
import numpy as np
import pyautogui
import time
from math import hypot
from detectorManos import detectorManos

# ============ CONFIGURACIÓN ============
wCam, hCam = 640, 480
frame_reduction = 100   # Reduce área activa
smooth = 5              # Suavizado
click_delay = 0.3       # Tiempo doble clic

pyautogui.FAILSAFE = False

# ============ VARIABLES ============
prev_x, prev_y = 0, 0
click_time = 0
pTime = 0

# ============ INICIO ============
cap = cv2.VideoCapture(0)
cap.set(3, wCam)
cap.set(4, hCam)

detector = detectorManos(maxManos=1)

screen_w, screen_h = pyautogui.size()

while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)

    # Dibujar zona activa
    cv2.rectangle(frame,
                  (frame_reduction, frame_reduction),
                  (wCam - frame_reduction, hCam - frame_reduction),
                  (255, 0, 255), 2)

    frame = detector.encontrarmanos(frame)
    lista, bbox = detector.encontrarposicion(frame, dibujar=False)

    if lista:

        # ================== PUNTOS ==================
        x_indice, y_indice = lista[8][1], lista[8][2]
        x_medio, y_medio  = lista[12][1], lista[12][2]

        # Limitar valores dentro de zona activa
        x_indice = np.clip(x_indice, frame_reduction, wCam - frame_reduction)
        y_indice = np.clip(y_indice, frame_reduction, hCam - frame_reduction)

        # ================== DETECCIÓN DE DEDOS ==================
        dedos = detector.tip
        abiertos = 0
        for i in range(1, 5):
            if lista[dedos[i]][2] < lista[dedos[i] - 2][2]:
                abiertos += 1

        # ================== MANO CERRADA ==================
        if abiertos == 0:
            cv2.putText(frame, "HAND CLOSED", (10, 60),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
            cv2.imshow("Control", frame)
            cv2.waitKey(1)
            continue

        # ================== MOVER MOUSE ==================
        mouse_x = np.interp(x_indice,
                            (frame_reduction, wCam - frame_reduction),
                            (0, screen_w))
        mouse_y = np.interp(y_indice,
                            (frame_reduction, hCam - frame_reduction),
                            (0, screen_h))

        curr_x = prev_x + (mouse_x - prev_x) / smooth
        curr_y = prev_y + (mouse_y - prev_y) / smooth

        pyautogui.moveTo(curr_x, curr_y)
        prev_x, prev_y = curr_x, curr_y

        # ================== DETECTAR CLIC ==================
        distancia = hypot(x_indice - x_medio, y_indice - y_medio)

        if distancia < 40 and abiertos >= 2:
            current_time = time.time()

            if (current_time - click_time) < click_delay:
                pyautogui.doubleClick()
                cv2.putText(frame, "DOUBLE CLICK", (10, 90),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            else:
                pyautogui.click()
                cv2.putText(frame, "CLICK", (10, 90),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

            click_time = current_time
            time.sleep(0.2)

        # ================== DIBUJO ==================
        cv2.circle(frame, (x_indice, y_indice), 10, (255, 0, 0), cv2.FILLED)
        cv2.circle(frame, (x_medio, y_medio), 10, (255, 0, 0), cv2.FILLED)

    # ================== FPS ==================
    cTime = time.time()
    fps = 1 / (cTime - pTime) if (cTime - pTime) != 0 else 0
    pTime = cTime

    cv2.putText(frame, f'FPS: {int(fps)}', (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

    cv2.imshow("Control", frame)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()