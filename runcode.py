
from deepface import DeepFace

DeepFace.stream(
    db_path="New folder/temp_db",
    enable_face_analysis=True,
)

print("Đã đóng luồng camera.")
