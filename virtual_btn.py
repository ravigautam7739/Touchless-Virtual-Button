import cv2
import mediapipe as mp
import pyautogui

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

# Virtual button area
button_x1, button_y1 = 200, 200
button_x2, button_y2 = 350, 350

while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)

    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    # Draw button
    cv2.rectangle(img, (button_x1, button_y1), (button_x2, button_y2), (0,255,0), 3)
    cv2.putText(img, "CLICK", (button_x1, button_y1-10),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

    if result.multi_hand_landmarks:
        for handLms in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(img, handLms, mp_hands.HAND_CONNECTIONS)

            # Index finger tip
            x = int(handLms.landmark[8].x * img.shape[1])
            y = int(handLms.landmark[8].y * img.shape[0])

            # Draw finger point
            cv2.circle(img, (x, y), 10, (255,0,0), -1)

            # Check if inside button
            if button_x1 < x < button_x2 and button_y1 < y < button_y2:
                cv2.putText(img, "Pressed!", (50, 50),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 3)
                pyautogui.press("space")

    cv2.imshow("Virtual Button", img)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()