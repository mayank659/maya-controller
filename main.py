import os
import time

import cv2
import mediapipe as mp
import pyautogui
from mediapipe.tasks.python import vision


MODEL_PATH = os.path.join(os.path.dirname(__file__), "models", "hand_landmarker.task")

if not os.path.exists(MODEL_PATH):
    print(f"Error: Model file not found at {MODEL_PATH}")
    print("Please run: python setup_models.py")
    raise SystemExit(1)

base_options = mp.tasks.BaseOptions(model_asset_path=MODEL_PATH)
options = vision.HandLandmarkerOptions(
    base_options=base_options,
    num_hands=1,
    min_hand_detection_confidence=0.6,
    min_hand_presence_confidence=0.6,
    min_tracking_confidence=0.6,
)
hand_landmarker = vision.HandLandmarker.create_from_options(options)

cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

if not cap.isOpened():
    hand_landmarker.close()
    print("Error: Could not open webcam. Check the camera connection or permissions.")
    raise SystemExit(1)

pyautogui.PAUSE = 0
screen_width, screen_height = pyautogui.size()
smoothed_x = None
smoothed_y = None
smooth_factor = 0.35
candidate_gesture = None
candidate_frames = 0
active_gesture = None
gesture_stable_frames = 4
scroll_up_boundary = 0.42
scroll_down_boundary = 0.58
scroll_repeat_interval = 0.08
last_scroll_time = 0.0


def extended_fingers(hand):
    """Return whether the index, middle, ring, and little fingers are raised."""
    tips = [8, 12, 16, 20]
    pips = [6, 10, 14, 18]
    return [hand[tip].y < hand[pip].y for tip, pip in zip(tips, pips)]


def draw_hand(frame, landmarks):
    """Draw detected hand landmarks and their connections."""
    connections = [
        (0, 1), (1, 2), (2, 3), (3, 4),
        (5, 6), (6, 7), (7, 8),
        (9, 10), (10, 11), (11, 12),
        (13, 14), (14, 15), (15, 16),
        (17, 18), (18, 19), (19, 20),
        (0, 5), (5, 9), (9, 13), (13, 17), (0, 17),
    ]
    frame_height, frame_width = frame.shape[:2]

    for landmark in landmarks:
        x = int(landmark.x * frame_width)
        y = int(landmark.y * frame_height)
        cv2.circle(frame, (x, y), 3, (0, 255, 0), -1)

    for start_index, end_index in connections:
        start = landmarks[start_index]
        end = landmarks[end_index]
        start_point = (int(start.x * frame_width), int(start.y * frame_height))
        end_point = (int(end.x * frame_width), int(end.y * frame_height))
        cv2.line(frame, start_point, end_point, (0, 200, 0), 2)


try:
    while True:
        success, frame = cap.read()
        if not success:
            print("Error: Could not read a frame from the webcam.")
            break

        # Flip before detection so the preview and cursor move in the same direction.
        frame = cv2.flip(frame, 1)
        frame_height, frame_width = frame.shape[:2]
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
        result = hand_landmarker.detect(mp_image)

        status = "Show your hand"

        if result.hand_landmarks:
            hand = result.hand_landmarks[0]
            draw_hand(frame, hand)

            index_tip = hand[8]
            target_x = int(index_tip.x * screen_width)
            target_y = int(index_tip.y * screen_height)

            if smoothed_x is None:
                smoothed_x = target_x
                smoothed_y = target_y
            else:
                smoothed_x += (target_x - smoothed_x) * smooth_factor
                smoothed_y += (target_y - smoothed_y) * smooth_factor

            cursor_x = max(0, min(screen_width - 1, int(smoothed_x)))
            cursor_y = max(0, min(screen_height - 1, int(smoothed_y)))
            finger_states = extended_fingers(hand)
            if not any(finger_states):
                detected_gesture = "closed"
            elif all(finger_states):
                detected_gesture = "open"
            elif finger_states[0] and finger_states[1] and not any(finger_states[2:]):
                detected_gesture = "scroll"
            else:
                detected_gesture = "move"

            if detected_gesture == candidate_gesture:
                candidate_frames += 1
            else:
                candidate_gesture = detected_gesture
                candidate_frames = 1

            if candidate_frames >= gesture_stable_frames:
                if detected_gesture != active_gesture:
                    if detected_gesture == "closed":
                        pyautogui.click(button="left")
                    elif detected_gesture == "open":
                        pyautogui.click(button="right")
                    active_gesture = detected_gesture

            if detected_gesture == "closed":
                status = "Closed hand: left click"
            elif detected_gesture == "open":
                status = "Open hand: right click"
            elif detected_gesture == "scroll":
                palm_y = hand[9].y
                status = "Scroll ready: hold hand high/low"
                if candidate_frames >= gesture_stable_frames and active_gesture == "scroll":
                    now = time.time()
                    if now - last_scroll_time >= scroll_repeat_interval:
                        if palm_y < scroll_up_boundary:
                            pyautogui.scroll(100)
                            status = "Scrolling up"
                            last_scroll_time = now
                        elif palm_y > scroll_down_boundary:
                            pyautogui.scroll(-100)
                            status = "Scrolling down"
                            last_scroll_time = now
                        else:
                            status = "Scroll paused: move hand higher/lower"
                else:
                    status = "Scroll ready: hold 2 fingers"
            else:
                pyautogui.moveTo(cursor_x, cursor_y)
                status = "Move mouse"
        else:
            candidate_gesture = None
            candidate_frames = 0
            active_gesture = None
            smoothed_x = None
            smoothed_y = None

        cv2.putText(
            frame, f"Mouse: {status}", (25, 40),
            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2,
        )
        cv2.putText(
            frame, "Fist: left click | Open palm: right click | 2 fingers: scroll | Other: move",
            (25, 75), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 2,
        )
        cv2.putText(
            frame, "Press Q to quit", (25, 110),
            cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 2,
        )
        cv2.imshow("Gesture Mouse Control", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
finally:
    cap.release()
    hand_landmarker.close()
    cv2.destroyAllWindows()
