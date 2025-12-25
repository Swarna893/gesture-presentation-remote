# src/utils.py
import numpy as np

def euclidean(a, b) -> float:
    return float(np.sqrt((a.x - b.x) ** 2 + (a.y - b.y) ** 2))

def finger_up(lm, tip, pip) -> bool:
    # TIP above PIP (y smaller) is reliable
    return lm[tip].y < lm[pip].y

def finger_down(lm, tip, pip) -> bool:
    return lm[tip].y > lm[pip].y

def stable_all(buf, val: bool, stable_frames: int) -> bool:
    buf.append(val)
    if len(buf) < stable_frames:
        return False
    return all(buf)
