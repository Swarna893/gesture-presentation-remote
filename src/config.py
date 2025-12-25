# src/config.py

# Keys (PowerPoint default)
START_KEY = "f5"
STOP_KEY = "esc"
NEXT_KEY = "right"
PREV_KEY = "left"

# Gesture stability and cooldown
STABLE_FRAMES = 4
COOLDOWN_SEC = 0.8

# MediaPipe settings
MIN_DETECTION_CONFIDENCE = 0.7
MIN_TRACKING_CONFIDENCE = 0.5
MAX_NUM_HANDS = 1

# OK sign distance threshold (tune if needed)
OK_DISTANCE_THRESHOLD = 0.055  # 0.045 to 0.065

# Pointer settings
POINTER_ALPHA = 0.25
POINTER_DEADZONE = 3
