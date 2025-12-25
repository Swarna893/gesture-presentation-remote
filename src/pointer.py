# src/pointer.py
import pyautogui

class PointerSmoother:
    def __init__(self, screen_w: int, screen_h: int, alpha: float, deadzone: int):
        self.screen_w = screen_w
        self.screen_h = screen_h
        self.alpha = alpha
        self.deadzone = deadzone
        self.sx = None
        self.sy = None

    def move(self, index_tip):
        tx = int(index_tip.x * self.screen_w)
        ty = int(index_tip.y * self.screen_h)

        if self.sx is None:
            self.sx, self.sy = tx, ty
        else:
            nx = int(self.alpha * tx + (1 - self.alpha) * self.sx)
            ny = int(self.alpha * ty + (1 - self.alpha) * self.sy)

            if abs(nx - self.sx) < self.deadzone:
                nx = self.sx
            if abs(ny - self.sy) < self.deadzone:
                ny = self.sy

            self.sx, self.sy = nx, ny

        pyautogui.moveTo(self.sx, self.sy)
