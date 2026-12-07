from app.services.landmark_service import detect_landmarks


description = (
    "A hallway with a door and stairs."
)

landmarks = detect_landmarks(
    description
)

print("===== LANDMARKS DETECTADOS =====")

for landmark in landmarks:
    print(landmark)

print("================================")