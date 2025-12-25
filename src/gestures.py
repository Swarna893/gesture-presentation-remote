# src/gestures.py
from collections import deque
import mediapipe as mp

from .utils import euclidean, finger_up, finger_down

mp_hands = mp.solutions.hands


def detect_open_palm(hand_landmarks) -> bool:
    """
    Open palm = index/middle/ring/pinky are UP.
    Thumb is ignored because it is noisy in webcam view.
    """
    lm = hand_landmarks.landmark
    H = mp_hands.HandLandmark
    return (
        finger_up(lm, H.INDEX_FINGER_TIP,  H.INDEX_FINGER_PIP) and
        finger_up(lm, H.MIDDLE_FINGER_TIP, H.MIDDLE_FINGER_PIP) and
        finger_up(lm, H.RING_FINGER_TIP,   H.RING_FINGER_PIP) and
        finger_up(lm, H.PINKY_TIP,         H.PINKY_PIP)
    )


def detect_fist(hand_landmarks) -> bool:
    """
    Fist = index/middle/ring/pinky are DOWN.
    Thumb ignored.
    """
    lm = hand_landmarks.landmark
    H = mp_hands.HandLandmark
    return (
        finger_down(lm, H.INDEX_FINGER_TIP,  H.INDEX_FINGER_PIP) and
        finger_down(lm, H.MIDDLE_FINGER_TIP, H.MIDDLE_FINGER_PIP) and
        finger_down(lm, H.RING_FINGER_TIP,   H.RING_FINGER_PIP) and
        finger_down(lm, H.PINKY_TIP,         H.PINKY_PIP)
    )


def detect_thumbs_up(hand_landmarks) -> bool:
    """
    Thumbs up:
    - thumb tip above thumb IP
    - index + middle down (required)
    - ring or pinky down (helps reduce false positives)
    """
    lm = hand_landmarks.landmark
    H = mp_hands.HandLandmark

    thumb_up = lm[H.THUMB_TIP].y < lm[H.THUMB_IP].y

    index_down = finger_down(lm, H.INDEX_FINGER_TIP, H.INDEX_FINGER_PIP)
    middle_down = finger_down(lm, H.MIDDLE_FINGER_TIP, H.MIDDLE_FINGER_PIP)
    ring_down = finger_down(lm, H.RING_FINGER_TIP, H.RING_FINGER_PIP)
    pinky_down = finger_down(lm, H.PINKY_TIP, H.PINKY_PIP)

    return bool(thumb_up and index_down and middle_down and (ring_down or pinky_down))


def detect_ok_sign(hand_landmarks, ok_dist_thresh: float) -> bool:
    """
    OK:
    - thumb tip close to index tip
    - middle/ring/pinky up
    """
    lm = hand_landmarks.landmark
    H = mp_hands.HandLandmark

    dist = euclidean(lm[H.THUMB_TIP], lm[H.INDEX_FINGER_TIP])
    is_circle = dist < ok_dist_thresh

    middle_up = finger_up(lm, H.MIDDLE_FINGER_TIP, H.MIDDLE_FINGER_PIP)
    ring_up = finger_up(lm, H.RING_FINGER_TIP, H.RING_FINGER_PIP)
    pinky_up = finger_up(lm, H.PINKY_TIP, H.PINKY_PIP)

    return bool(is_circle and middle_up and ring_up and pinky_up)
