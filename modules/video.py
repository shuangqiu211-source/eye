import cv2
from modules.eye import correct_eye

def process_video(path, eye=True, audio=True, subtitle=True):
    cap=cv2.VideoCapture(path)

    fps=cap.get(cv2.CAP_PROP_FPS)
    w=int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h=int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    out="output/result.mp4"

    writer=cv2.VideoWriter(
        out,
        cv2.VideoWriter_fourcc(*"mp4v"),
        fps,
        (w,h)
    )

    while True:
        ret,frame=cap.read()
        if not ret:
            break

        if eye:
            frame=correct_eye(frame)

        writer.write(frame)

    cap.release()
    writer.release()

    return out
