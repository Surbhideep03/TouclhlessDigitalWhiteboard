import cv2
import numpy as np
from hand_tracking import HandDetector

cap = cv2.VideoCapture(0)

cap.set(3, 1280)
cap.set(4, 720)

detector = HandDetector()

canvas = np.zeros((720, 1280, 3), np.uint8)

xp, yp = 0, 0

while True:

    success, img = cap.read()

    if not success:
        break

    img = cv2.flip(img, 1)

    img = detector.findHands(img)

    lmList = detector.findPosition(img)

    lmList = detector.findPosition(img)

    if len(lmList) != 0:

        fingers = detector.fingersUp(lmList)

        x = lmList[8][1]
        y = lmList[8][2]

        cv2.circle(img, (x, y), 10, (255, 0, 255), cv2.FILLED)

        # DRAW MODE ☝️
        if fingers[1] == 1 and fingers[2] == 0:

            if xp == 0 and yp == 0:
                xp, yp = x, y

            cv2.line(
                canvas,
                (xp, yp),
                (x, y),
                (255, 0, 255),
                10
            )

            xp, yp = x, y

        # SELECTION MODE ✌️
        elif fingers[1] == 1 and fingers[2] == 1:

            xp, yp = 0, 0

    else:
        xp, yp = 0, 0

    gray = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)

    _, inv = cv2.threshold(
        gray,
        50,
        255,
        cv2.THRESH_BINARY_INV
    )

    inv = cv2.cvtColor(inv, cv2.COLOR_GRAY2BGR)

    img = cv2.bitwise_and(img, inv)

    img = cv2.bitwise_or(img, canvas)

    cv2.imshow("Air Canvas", img)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()