# drawing_state.py — Manages drawing points, color selection, and rendering strokes

import cv2
from collections import deque
from config import COLORS, PINCH_THRESHOLD, BUTTONS


class DrawingState:
    """
    Keeps track of all drawn strokes across four color channels
    and handles gesture-based interactions (color select, clear, draw).
    """

    def __init__(self):
        self.color_index = 0          # Active color (0=Blue,1=Green,2=Red,3=Yellow)
        self._reset_points()

    # ── Public API ────────────────────────────────────────────────────────────

    def handle_gesture(self, landmarks: list, paint_window):
        """
        Interpret the hand position and update drawing state.

        - Pinch (thumb close to forefinger) → lift pen (start new stroke)
        - Forefinger in button bar          → color select or clear
        - Otherwise                         → draw at forefinger tip

        Returns the (possibly modified) paint_window.
        """
        forefinger = (landmarks[8][0], landmarks[8][1])
        thumb      = (landmarks[4][0], landmarks[4][1])
        cx, cy     = forefinger

        if (thumb[1] - cy) < PINCH_THRESHOLD:
            # Pinch detected — lift the pen
            self._new_stroke()

        elif cy <= 65:
            # Forefinger is inside the button bar
            paint_window = self._handle_button(cx, paint_window)

        else:
            # Normal drawing
            self._append_point(forefinger)

        return paint_window

    def handle_no_hand(self):
        """Called each frame when no hand is detected — lifts pen to avoid artefacts."""
        self._new_stroke()

    def draw_strokes(self, frame, paint_window):
        """Render all recorded strokes onto both the webcam frame and paint canvas."""
        all_points = [self._bpoints, self._gpoints, self._rpoints, self._ypoints]

        for color_i, strokes in enumerate(all_points):
            color = COLORS[color_i]
            for stroke in strokes:
                for k in range(1, len(stroke)):
                    if stroke[k - 1] is None or stroke[k] is None:
                        continue
                    cv2.line(frame,        stroke[k - 1], stroke[k], color, 2)
                    cv2.line(paint_window, stroke[k - 1], stroke[k], color, 2)

        return frame, paint_window

    # ── Internal helpers ──────────────────────────────────────────────────────

    def _reset_points(self):
        """Initialise (or reset) all four color stroke lists."""
        self._bpoints = [deque(maxlen=512)]
        self._gpoints = [deque(maxlen=512)]
        self._rpoints = [deque(maxlen=512)]
        self._ypoints = [deque(maxlen=512)]

        self._bidx = 0
        self._gidx = 0
        self._ridx = 0
        self._yidx = 0

    def _new_stroke(self):
        """Append an empty deque to each color list to begin a new stroke segment."""
        self._bpoints.append(deque(maxlen=512)); self._bidx += 1
        self._gpoints.append(deque(maxlen=512)); self._gidx += 1
        self._rpoints.append(deque(maxlen=512)); self._ridx += 1
        self._ypoints.append(deque(maxlen=512)); self._yidx += 1

    def _append_point(self, point):
        """Add a point to the active stroke of the currently selected color."""
        if self.color_index == 0:
            self._bpoints[self._bidx].appendleft(point)
        elif self.color_index == 1:
            self._gpoints[self._gidx].appendleft(point)
        elif self.color_index == 2:
            self._rpoints[self._ridx].appendleft(point)
        elif self.color_index == 3:
            self._ypoints[self._yidx].appendleft(point)

    def _handle_button(self, cx: int, paint_window):
        """Map the forefinger x-position to a button action."""
        bx1, _, bx2, _ = BUTTONS["CLEAR"]
        if bx1 <= cx <= bx2:
            self._reset_points()
            paint_window[67:, :, :] = 255   # wipe canvas below buttons
        elif BUTTONS["BLUE"][0]   <= cx <= BUTTONS["BLUE"][2]:
            self.color_index = 0
        elif BUTTONS["GREEN"][0]  <= cx <= BUTTONS["GREEN"][2]:
            self.color_index = 1
        elif BUTTONS["RED"][0]    <= cx <= BUTTONS["RED"][2]:
            self.color_index = 2
        elif BUTTONS["YELLOW"][0] <= cx <= BUTTONS["YELLOW"][2]:
            self.color_index = 3
        return paint_window
