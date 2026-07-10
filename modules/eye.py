from modules.face import detect_face

def correct_eye(frame):
    face = detect_face(frame)

    # 这里预留EyeMock级Gaze Correction模型接口
    # 接入PyTorch gaze model即可升级

    return frame
