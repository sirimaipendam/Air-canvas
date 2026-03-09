# config.py — All constants and configuration values for Air Canvas

import os
import numpy as np

# ── Canvas dimensions ────────────────────────────────────────────────────────
CANVAS_HEIGHT = 471
CANVAS_WIDTH  = 636

# ── Button regions (x1, y1, x2, y2) ─────────────────────────────────────────
BUTTONS = {
    "CLEAR":  (40,  1, 140, 65),
    "BLUE":   (160, 1, 255, 65),
    "GREEN":  (275, 1, 370, 65),
    "RED":    (390, 1, 485, 65),
    "YELLOW": (505, 1, 600, 65),
}

# Button label positions (x, y)
BUTTON_LABELS = {
    "CLEAR":  (49,  33),
    "BLUE":   (185, 33),
    "GREEN":  (298, 33),
    "RED":    (420, 33),
    "YELLOW": (520, 33),
}

# ── Colors in BGR format ──────────────────────────────────────────────────────
COLORS = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (0, 255, 255)]  # Blue, Green, Red, Yellow
COLOR_NAMES = ["BLUE", "GREEN", "RED", "YELLOW"]

# Border colors for each button
BUTTON_COLORS = {
    "CLEAR":  (0, 0, 0),
    "BLUE":   (255, 0, 0),
    "GREEN":  (0, 255, 0),
    "RED":    (0, 0, 255),
    "YELLOW": (0, 255, 255),
}

# ── MediaPipe model ───────────────────────────────────────────────────────────
MODEL_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hand_landmarker.task")

# ── Hand skeleton connections ─────────────────────────────────────────────────
HAND_CONNECTIONS = [
    (0, 1), (1, 2), (2, 3), (3, 4),       # Thumb
    (0, 5), (5, 6), (6, 7), (7, 8),       # Index finger
    (5, 9), (9, 10), (10, 11), (11, 12),  # Middle finger
    (9, 13), (13, 14), (14, 15), (15, 16),# Ring finger
    (13, 17), (17, 18), (18, 19), (19, 20), (0, 17),  # Pinky + palm
]

# ── Gesture threshold ─────────────────────────────────────────────────────────
# If (thumb_y - forefinger_y) < this value, treat it as a "pinch" (pen lift)
PINCH_THRESHOLD = 30
