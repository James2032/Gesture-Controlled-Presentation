
import pyautogui
import cv2
import mediapipe as mp
import time

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
RunningMode = mp.tasks.vision.RunningMode

options = HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path="hand_landmarker.task"),
    running_mode=RunningMode.IMAGE,
    num_hands=1
)

cap = cv2.VideoCapture(0)

# Cooldown settings
cooldown = 3
last_gesture_time = -cooldown
gesture_ready = True
last_command = "No gesture"

with HandLandmarker.create_from_options(options) as landmarker:
    while True:
        success, frame = cap.read()

        if not success:
            break

        frame = cv2.flip(frame, 1)
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb
        )

        result = landmarker.detect(image)
        gesture = "No gesture"

        for hand in result.hand_landmarks:
            height, width = frame.shape[:2]

            # Draw green dots on hand landmarks
            for point in hand:
                x = int(point.x * width)
                y = int(point.y * height)
                cv2.circle(frame, (x, y), 4, (0, 255, 0), -1)

            # Check which fingers are raised
            index_up = hand[8].y < hand[6].y
            middle_up = hand[12].y < hand[10].y
            ring_up = hand[16].y < hand[14].y
            pinky_up = hand[20].y < hand[18].y

            # Two fingers = Next Slide
            if index_up and middle_up and not ring_up and not pinky_up:
                gesture = "Next Slide"

            # One finger = Previous Slide
            elif index_up and not middle_up and not ring_up and not pinky_up:
                gesture = "Previous Slide"

        current_time = time.monotonic()

        time_remaining = max(
            0,
            cooldown - (current_time - last_gesture_time)
        )

        # Reset when the user lowers their fingers
        # or moves their hand out of view
        if gesture == "No gesture":
            gesture_ready = True

        # Accept a gesture only when ready and cooldown is over
        if (
            gesture != "No gesture"
            and gesture_ready
            and time_remaining == 0
        ):
            last_command = gesture
            last_gesture_time = current_time
            gesture_ready = False

            print("Gesture recognized:", gesture)

            # Control the presentation
            if gesture == "Next Slide":
                pyautogui.press("right")

            elif gesture == "Previous Slide":
                pyautogui.press("left")

        # Display detected gesture
        cv2.putText(
            frame,
            gesture,
            (30, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        # Display cooldown status
        time_remaining = max(
            0,
            cooldown - (time.monotonic() - last_gesture_time)
        )

        if time_remaining > 0:
            status = f"Cooldown: {time_remaining:.1f}s"
        elif not gesture_ready:
            status = "Lower fingers to reset"
        else:
            status = "Ready"

        cv2.putText(
            frame,
            status,
            (30, 100),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 255),
            2
        )

        # Display the last accepted command
        cv2.putText(
            frame,
            "Last command: " + last_command,
            (30, 150),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )

        cv2.imshow("Gesture Control", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

cap.release()
cv2.destroyAllWindows()



