import cv2
import mediapipe as mp
import pyautogui
import win32gui
import win32con
import time


def set_window_topmost(window_name):
    hwnd = win32gui.FindWindow(None, window_name)
    if hwnd:
        win32gui.SetWindowPos(
            hwnd,
            win32con.HWND_TOPMOST,
            0, 0, 0, 0,
            win32con.SWP_NOMOVE | win32con.SWP_NOSIZE
        )


def focus_browser():
    try:
        windows = pyautogui.getWindowsWithTitle("Chrome")
        if windows:
            windows[0].activate()
            time.sleep(0.1)
    except:
        pass


mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=2,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)


def count_fingers(hand_landmarks):
    tip_ids = [4, 8, 12, 16, 20]
    fingers = []

    if hand_landmarks.landmark[tip_ids[0]].x < hand_landmarks.landmark[3].x:
        fingers.append(1)
    else:
        fingers.append(0)

    for i in range(1, 5):
        if hand_landmarks.landmark[tip_ids[i]].y < hand_landmarks.landmark[tip_ids[i] - 2].y:
            fingers.append(1)
        else:
            fingers.append(0)

    return fingers


def detect_peace(fingers):
    return (
        fingers[1] == 1 and
        fingers[2] == 1 and
        fingers[3] == 0 and
        fingers[4] == 0
    )


cap = cv2.VideoCapture(0)
window_name = "Gesture Control"

last_action = 0
cooldown = 0.8

print("Hanya tangan kanan yang aktif")
print("✌ Peace = Scroll Bawah")
print("☝ 1 Jari = Scroll Atas")

while True:
    success, img = cap.read()
    if not success:
        break

    img = cv2.flip(img, 1)
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRGB)

    if results.multi_hand_landmarks and results.multi_handedness:
        for idx, handLms in enumerate(results.multi_hand_landmarks):

            hand_label = results.multi_handedness[idx].classification[0].label

            # Hanya tangan kanan
            if hand_label == "Right":
                fingers = count_fingers(handLms)

                if time.time() - last_action > cooldown:
                    focus_browser()

                    if detect_peace(fingers):
                        pyautogui.scroll(-400)
                        print("Scroll Bawah")
                        last_action = time.time()

                    elif fingers.count(1) == 1:
                        pyautogui.scroll(400)
                        print("Scroll Atas")
                        last_action = time.time()

    cv2.imshow(window_name, img)
    set_window_topmost(window_name)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()