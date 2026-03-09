# canvas.py — Manages the paint canvas window and UI buttons drawn on frames

import cv2
import numpy as np
from config import (
    CANVAS_HEIGHT, CANVAS_WIDTH,
    BUTTONS, BUTTON_LABELS, BUTTON_COLORS,
)


def create_paint_window() -> np.ndarray:
    """Create and return a fresh white paint canvas with buttons drawn on it."""
    canvas = np.zeros((CANVAS_HEIGHT, CANVAS_WIDTH, 3), dtype=np.uint8) + 255
    canvas = _draw_buttons(canvas)
    return canvas


def draw_buttons_on_frame(frame: np.ndarray) -> np.ndarray:
    """Overlay the color-selection buttons onto a webcam frame."""
    return _draw_buttons(frame)


def clear_canvas(canvas: np.ndarray) -> np.ndarray:
    """Wipe everything below the button bar, leaving buttons intact."""
    canvas[67:, :, :] = 255
    return canvas


# ── Internal helper ───────────────────────────────────────────────────────────

def _draw_buttons(image: np.ndarray) -> np.ndarray:
    """Draw button rectangles and text labels onto any image."""
    for name, (x1, y1, x2, y2) in BUTTONS.items():
        color = BUTTON_COLORS[name]
        cv2.rectangle(image, (x1, y1), (x2, y2), color, 2)

    for name, (tx, ty) in BUTTON_LABELS.items():
        cv2.putText(image, name, (tx, ty),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 2, cv2.LINE_AA)

    return image
