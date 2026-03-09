# main.py — Air Canvas entry point
# Ties together hand tracking, drawing state, and the paint canvas.

import cv2

from canvas        import create_paint_window, draw_buttons_on_frame
from hand_tracker  import HandTracker
from drawing_state import DrawingState



def main():
    # ── Initialise components ─────────────────────────────────────────────────
    tracker      = HandTracker()
    drawing      = DrawingState()
    paint_window = create_paint_window()

    cv2.namedWindow("Air Canvas", cv2.WINDOW_AUTOSIZE)

    cap = cv2.VideoCapture(0)

    # ── Main loop ─────────────────────────────────────────────────────────────
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Mirror the frame so movement feels natural
        frame = cv2.flip(frame, 1)
        h, w  = frame.shape[:2]

        # Draw UI buttons on the live frame
        frame = draw_buttons_on_frame(frame)

        # Detect hand landmarks
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        landmarks = tracker.get_landmarks(frame_rgb, w, h)

        if landmarks:
            # Visualise the hand skeleton
            tracker.draw_landmarks(frame, landmarks)

            # Highlight forefinger tip
            tip = (landmarks[8][0], landmarks[8][1])
            cv2.circle(frame, tip, 3, (0, 255, 0), -1)

            # Update drawing based on gesture
            paint_window = drawing.handle_gesture(landmarks, paint_window)
        else:
            # No hand detected — lift the pen
            drawing.handle_no_hand()

        # Render all strokes onto frame and canvas
        frame, paint_window = drawing.draw_strokes(frame, paint_window)

        # Resize paint canvas to match the frame size, then combine side-by-side
        paint_resized = cv2.resize(paint_window.astype('uint8'), (w, h))

        # Add labels so user knows which side is which
        cv2.putText(frame,         "Camera",  (10, h - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1)
        cv2.putText(paint_resized, "Canvas",  (10, h - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (150, 150, 150), 1)

        combined = cv2.hconcat([frame, paint_resized])
        cv2.imshow("Air Canvas", combined)

        if cv2.waitKey(1) == ord("q"):
            break

    # ── Cleanup ───────────────────────────────────────────────────────────────
    cap.release()
    cv2.destroyAllWindows()
    tracker.close()


if __name__ == "__main__":
    main()