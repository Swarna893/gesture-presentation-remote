# src/main.py
import cv2
import mediapipe as mp
import pyautogui

from .config import (
    MIN_DETECTION_CONFIDENCE, MIN_TRACKING_CONFIDENCE, MAX_NUM_HANDS
)
from .pointer import PointerSmoother
from .controller import GestureController


def main():
    print("Starting Gesture Presentation Remote...")

    # Screen
    screen_w, screen_h = pyautogui.size()

    # Pointer smoother + controller
    pointer = PointerSmoother(screen_w, screen_h, alpha=0.25, deadzone=3)
    controller = GestureController(pointer)

    # MediaPipe
    mp_hands = mp.solutions.hands
    mp_drawing = mp.solutions.drawing_utils
    hands = mp_hands.Hands(
        min_detection_confidence=MIN_DETECTION_CONFIDENCE,
        min_tracking_confidence=MIN_TRACKING_CONFIDENCE,
        max_num_hands=MAX_NUM_HANDS
    )

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("ERROR: Webcam not found. Try VideoCapture(1).")
        return

    cv2.namedWindow("Gesture Presentation Remote", cv2.WINDOW_NORMAL)

    status = "Ready"
    pointer_mode = False
    slideshow_running = False

    while cap.isOpened():
        ok, frame = cap.read()
        if not ok:
            continue

        frame = cv2.flip(frame, 1)
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(rgb)

        if results.multi_hand_landmarks:
            hl = results.multi_hand_landmarks[0]
            mp_drawing.draw_landmarks(frame, hl, mp_hands.HAND_CONNECTIONS)

            status, pointer_mode, slideshow_running = controller.process(hl)
        else:
            controller.reset_buffers()
            status = "No hand"

        # Overlay
        cv2.putText(frame, f"Pointer: {'ON' if pointer_mode else 'OFF'}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.85, (0, 255, 0), 2)

        cv2.putText(frame, f"Slideshow: {'RUNNING' if slideshow_running else 'STOPPED'}", (10, 60),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.75, (255, 255, 0), 2)

        cv2.putText(frame, f"Status: {status}", (10, 90),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)

        help_lines = [
            "Thumbs Up : Start/Stop (F5 / ESC)",
            "Open Palm : Next Slide",
            "Fist      : Previous Slide",
            "OK Sign   : Toggle Pointer",
            "Press 'q' : Quit"
        ]
        for i, line in enumerate(help_lines):
            cv2.putText(frame, line, (10, 140 + i * 26),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

        cv2.imshow("Gesture Presentation Remote", frame)

        if cv2.waitKey(5) & 0xFF == ord("q"):
            break


    cap.release()
    cv2.destroyAllWindows()
    print("Exited cleanly.")


if __name__ == "__main__":
    main()
