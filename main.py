import cv2
from deepface import DeepFace
from collections import deque, Counter

cap = cv2.VideoCapture(0)
emotion_history = deque(maxlen=15)  # store last 15 emotions
stable_emotion = "neutral"

while True:
    ret, frame = cap.read()
    if not ret:
        break

    try:
        # Analyze the current frame
        result = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False)
        current_emotion = result[0]['dominant_emotion']
        emotion_history.append(current_emotion)

        # Find the most frequent emotion in recent frames
        stable_emotion = Counter(emotion_history).most_common(1)[0][0]
    except Exception as e:
        print("Error:", e)

    # Show text
    cv2.putText(frame, f"Emotion: {stable_emotion}", (50, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    # Show corresponding image
    img = cv2.imread(f"assets/{stable_emotion}.png")
    if img is not None:
        img = cv2.resize(img, (200, 200))
        cv2.imshow("Emotion Icon", img)

    cv2.imshow('Emotion Detection', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
