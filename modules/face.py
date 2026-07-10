import mediapipe as mp

mesh = mp.solutions.face_mesh.FaceMesh(
    refine_landmarks=True
)

def detect_face(frame):
    rgb = frame[:,:,::-1]
    result = mesh.process(rgb)

    if result.multi_face_landmarks:
        return result.multi_face_landmarks[0]

    return None
