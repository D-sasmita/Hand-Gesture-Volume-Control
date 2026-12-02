
import cv2
import mediapipe as mp
import math
import numpy as np
import subprocess
import time

# Initialize MediaPipe
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# Initialize webcam
cap = cv2.VideoCapture(0)

# Volume control settings
min_distance = 30
max_distance = 200

min_volume = 0
max_volume = 100

previous_volume = -1
last_update_time = 0

while True:

    success, frame = cap.read()

    if not success:
        print("Failed to capture video")
        break

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)

    if results.multi_hand_landmarks:

        for hand_landmarks in results.multi_hand_landmarks:

            mp_drawing.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            height, width, channels = frame.shape

            # Thumb tip
            thumb = hand_landmarks.landmark[4]
            thumb_x = int(thumb.x * width)
            thumb_y = int(thumb.y * height)

            # Index fingertip
            index = hand_landmarks.landmark[8]
            index_x = int(index.x * width)
            index_y = int(index.y * height)

            # Draw fingertips
            cv2.circle(frame, (thumb_x, thumb_y), 10, (255, 0, 255), cv2.FILLED)
            cv2.circle(frame, (index_x, index_y), 10, (255, 0, 255), cv2.FILLED)

            # Draw connecting line
            cv2.line(
                frame,
                (thumb_x, thumb_y),
                (index_x, index_y),
                (255, 0, 255),
                3
            )

            # Calculate distance
            distance = math.hypot(
                index_x - thumb_x,
                index_y - thumb_y
            )

            # Map distance to volume
            volume = np.interp(
                distance,
                [min_distance, max_distance],
                [min_volume, max_volume]
            )

            volume_level = int(volume)

            # Update system volume only when necessary
            current_time = time.time()

            if (
                abs(volume_level - previous_volume) >= 2
                and current_time - last_update_time >= 0.15
            ):

                subprocess.run(
                    [
                        "osascript",
                        "-e",
                        f"set volume output volume {volume_level}"
                    ],
                    check=False,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL
                )

                previous_volume = volume_level
                last_update_time = current_time

            # Display distance
            cv2.putText(
                frame,
                f"Distance: {int(distance)} px",
                (20, 50),
                cv2.FONT_HERSHEY_PLAIN,
                2,
                (0, 255, 0),
                2
            )

            # Display volume
            cv2.putText(
                frame,
                f"Volume: {volume_level}%",
                (20, 90),
                cv2.FONT_HERSHEY_PLAIN,
                2,
                (0, 255, 255),
                2
            )

            # Draw volume bar
            bar_x = 20
            bar_y = 120
            bar_width = 200
            bar_height = 20

            filled_width = int(volume_level * 2)

            cv2.rectangle(
                frame,
                (bar_x, bar_y),
                (bar_x + bar_width, bar_y + bar_height),
                (255, 255, 255),
                2
            )

            cv2.rectangle(
                frame,
                (bar_x, bar_y),
                (bar_x + filled_width, bar_y + bar_height),
                (0, 255, 0),
                cv2.FILLED
            )

    cv2.imshow("Hand Gesture Volume Control", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
hands.close()
cv2.destroyAllWindows()
