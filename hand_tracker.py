# hand_tracker.py — Wraps MediaPipe HandLandmarker (Tasks API) for hand detection

import cv2
import mediapipe as mp
from config import MODEL_PATH, HAND_CONNECTIONS


class HandTracker:
    """Detects hand landmarks in a single frame using the MediaPipe Tasks API."""

    def __init__(self):
        BaseOptions         = mp.tasks.BaseOptions
        HandLandmarker      = mp.tasks.vision.HandLandmarker
        HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
        VisionRunningMode   = mp.tasks.vision.RunningMode

        options = HandLandmarkerOptions(
            base_options=BaseOptions(model_asset_path=MODEL_PATH),
            running_mode=VisionRunningMode.IMAGE,
            num_hands=1,
            min_hand_detection_confidence=0.7,
        )
        self._landmarker = HandLandmarker.create_from_options(options)

    def get_landmarks(self, frame_rgb, frame_w: int, frame_h: int):
        """
        Run hand detection on an RGB frame.

        Returns a list of [x, y] pixel coordinates for all 21 landmarks,
        or an empty list if no hand is found.
        """
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame_rgb)
        result   = self._landmarker.detect(mp_image)

        if not result.hand_landmarks:
            return []

        landmarks = []
        for lm in result.hand_landmarks[0]:   # first hand only
            landmarks.append([int(lm.x * frame_w), int(lm.y * frame_h)])
        return landmarks

    def draw_landmarks(self, frame, landmarks: list):
        """Draw skeleton connections and joint dots onto the frame."""
        for (a, b) in HAND_CONNECTIONS:
            pt1 = (landmarks[a][0], landmarks[a][1])
            pt2 = (landmarks[b][0], landmarks[b][1])
            cv2.line(frame, pt1, pt2, (0, 200, 200), 2)

        for lmk in landmarks:
            cv2.circle(frame, (lmk[0], lmk[1]), 4, (255, 0, 255), -1)

    def close(self):
        """Release the underlying MediaPipe landmarker."""
        self._landmarker.close()
