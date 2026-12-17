
import streamlit as st
import cv2
import mediapipe as mp
import numpy as np
from PIL import Image

# =====================================
# 1. PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Hand Gesture Control",
    page_icon="✋",
    layout="wide"
)

st.title("✋ Hand Gesture Control")
st.markdown(
    "### AI-Based Hand Gesture Recognition using OpenCV and MediaPipe"
)

st.write(
    "Capture your hand using your webcam "
    "to identify the gesture."
)

# =====================================
# 2. MEDIAPIPE INITIALIZATION
# =====================================

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

# =====================================
# 3. GESTURE RECOGNITION
# =====================================

def recognize_gesture(hand_landmarks, hand_label):

    landmarks = hand_landmarks.landmark

    fingers = []

    # Thumb detection
    if hand_label == "Right":
        thumb = landmarks[4].x < landmarks[3].x
    else:
        thumb = landmarks[4].x > landmarks[3].x

    fingers.append(thumb)

    # Other four fingers
    tips = [8, 12, 16, 20]
    pips = [6, 10, 14, 18]

    for tip, pip in zip(tips, pips):

        if landmarks[tip].y < landmarks[pip].y:
            fingers.append(True)
        else:
            fingers.append(False)

    finger_count = sum(fingers)

    gestures = {
        0: "Fist",
        1: "One Finger",
        2: "Two Fingers",
        3: "Three Fingers",
        4: "Four Fingers",
        5: "Open Palm"
    }

    return gestures.get(finger_count, "Unknown"), finger_count


# =====================================
# 4. WEBCAM IMAGE CAPTURE
# =====================================

st.subheader("📷 Hand Detection")

image_file = st.camera_input("Capture your hand")

if image_file is not None:

    # Convert image to NumPy array
    image = Image.open(image_file).convert("RGB")
    frame = np.array(image)

    # MediaPipe processing
    with mp_hands.Hands(
        static_image_mode=True,
        max_num_hands=2,
        min_detection_confidence=0.7
    ) as hands:

        results = hands.process(frame)

        if results.multi_hand_landmarks:

            for hand_landmarks, handedness in zip(
                results.multi_hand_landmarks,
                results.multi_handedness
            ):

                hand_label = (
                    handedness.classification[0].label
                )

                # Draw landmarks
                mp_drawing.draw_landmarks(
                    frame,
                    hand_landmarks,
                    mp_hands.HAND_CONNECTIONS
                )

                # Recognize gesture
                gesture, count = recognize_gesture(
                    hand_landmarks,
                    hand_label
                )

                st.success(
                    f"Detected Gesture: {gesture}"
                )

                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        "Fingers Raised",
                        count
                    )

                with col2:
                    st.metric(
                        "Detected Hand",
                        hand_label
                    )

            # Display processed image
            st.image(
                frame,
                caption="Detected Hand Landmarks",
                use_container_width=True
            )

        else:

            st.warning(
                "No hand detected. Please try again."
            )

# =====================================
# 5. GESTURE INFORMATION
# =====================================

st.divider()

st.subheader("Supported Gestures")

col1, col2, col3 = st.columns(3)

with col1:
    st.write("✊ Fist")
    st.write("☝️ One Finger")

with col2:
    st.write("✌️ Two Fingers")
    st.write("Three Fingers")

with col3:
    st.write("Four Fingers")
    st.write("✋ Open Palm")

st.caption(
    "Developed using Python, OpenCV, MediaPipe and Streamlit."
)
