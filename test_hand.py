import cv2
from hand_tracking import HandDetector

cap = cv2.VideoCapture(0)

detector = HandDetector()

while True:

    success, img = cap.read()
    img = cv2.flip(img, 1)

    img = detector.findHands(img)

    lmList = detector.findPosition(img)

    if len(lmList) != 0:
        x = lmList[8][1]
        y = lmList[8][2]

        print("Index Finger:", x, y)

        cv2.circle(img, (x, y), 10, (255, 0, 255), cv2.FILLED)

    cv2.imshow("Hand Tracking", img)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()