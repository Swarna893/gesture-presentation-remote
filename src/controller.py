# src/controller.py
import time
from collections import deque
import pyautogui
import mediapipe as mp

from .config import (
    START_KEY, STOP_KEY, NEXT_KEY, PREV_KEY,
    STABLE_FRAMES, COOLDOWN_SEC, OK_DISTANCE_THRESHOLD
)
from .utils import stable_all
from .gestures import (
    detect_open_palm, detect_fist, detect_thumbs_up, detect_ok_sign
)

mp_hands = mp.solutions.hands


class GestureController:
    def __init__(self, pointer_smoother):
        self.pointer_smoother = pointer_smoother

        self.pointer_mode = False
        self.slideshow_running = False

        self.last_action_time = 0.0

        self.thumb_buf = deque(maxlen=STABLE_FRAMES)
        self.palm_buf = deque(maxlen=STABLE_FRAMES)
        self.fist_buf = deque(maxlen=STABLE_FRAMES)
        self.ok_buf = deque(maxlen=STABLE_FRAMES)

        self.status = "Ready"

    def reset_buffers(self):
        self.thumb_buf.clear()
        self.palm_buf.clear()
        self.fist_buf.clear()
        self.ok_buf.clear()

    def start_slideshow(self):
        pyautogui.press(START_KEY)
        self.slideshow_running = True

    def stop_slideshow(self):
        pyautogui.press(STOP_KEY)
        self.slideshow_running = False

    def process(self, hand_landmarks):
        """
        Call this once per frame when a hand exists.
        Returns (status_text, pointer_mode, slideshow_running)
        """
        now = time.time()
        in_cooldown = (now - self.last_action_time) < COOLDOWN_SEC

        # raw detections
        raw_ok = detect_ok_sign(hand_landmarks, OK_DISTANCE_THRESHOLD)
        raw_thumb = detect_thumbs_up(hand_landmarks)
        raw_palm = detect_open_palm(hand_landmarks)
        raw_fist = detect_fist(hand_landmarks)

        # stable detections
        trig_ok = stable_all(self.ok_buf, raw_ok, STABLE_FRAMES)
        trig_thumb = stable_all(self.thumb_buf, raw_thumb, STABLE_FRAMES)
        trig_palm = stable_all(self.palm_buf, raw_palm, STABLE_FRAMES)
        trig_fist = stable_all(self.fist_buf, raw_fist, STABLE_FRAMES)

        stable_count = sum([trig_ok, trig_thumb, trig_palm, trig_fist])

        if in_cooldown:
            # only show cooldown if you are actually doing a gesture
            if raw_ok or raw_thumb or raw_palm or raw_fist:
                self.status = "Cooldown..."
            else:
                self.status = "Ready"
            return self.status, self.pointer_mode, self.slideshow_running

        # no cooldown
        if stable_count == 1:
            # priority: OK > thumbs > palm > fist
            if trig_ok:
                self.pointer_mode = not self.pointer_mode
                self.status = f"OK -> Pointer {'ON' if self.pointer_mode else 'OFF'}"
                self.last_action_time = now
                self.ok_buf.clear()

            elif trig_thumb:
                if not self.slideshow_running:
                    self.start_slideshow()
                    self.status = "Thumbs Up -> START"
                else:
                    self.stop_slideshow()
                    self.status = "Thumbs Up -> STOP"
                self.last_action_time = now
                self.thumb_buf.clear()

            elif trig_palm:
                pyautogui.press(NEXT_KEY)
                self.status = "Open Palm -> Next"
                self.last_action_time = now
                self.palm_buf.clear()

            elif trig_fist:
                pyautogui.press(PREV_KEY)
                self.status = "Fist -> Previous"
                self.last_action_time = now
                self.fist_buf.clear()

        elif stable_count > 1:
            self.status = "Conflicting gesture - adjust hand"
        else:
            self.status = "Hand detected"

        # pointer move
        if self.pointer_mode:
            lm = hand_landmarks.landmark
            index_tip = lm[mp_hands.HandLandmark.INDEX_FINGER_TIP]
            self.pointer_smoother.move(index_tip)

        return self.status, self.pointer_mode, self.slideshow_running
