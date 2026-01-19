import cv2
import os

# Settings:
resize = 3

# Ramp for use:
# RAMP = "$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\\|()1{}[]?-_+~<>i!lI;:,\"^`'. "
# RAMP = "@%#*+=-:. "
RAMP = "█▓▒░ "

vid = cv2.VideoCapture("video.mp4")

if not vid.isOpened():
    raise FileNotFoundError("Failed to open file")

dimensions = (
    int(vid.get(cv2.CAP_PROP_FRAME_WIDTH)),
    int(vid.get(cv2.CAP_PROP_FRAME_HEIGHT)),
)

while True:
    print("\x1b[H", end="")  # Clears the terminal

    ret, frame = vid.read()
    if not ret:
        break

    # Makes the video grayscale
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # TODO: make the filesize smaller using resize

    ascii_frame = ""
    for x in range(dimensions[1]):
        newline = ""
        for y in range(dimensions[0]):
            ch = RAMP[int(frame[x][y]) * (len(RAMP) - 1) // 255]
            newline += ch
        ascii_frame += newline + "\n"
    print(ascii_frame)

vid.release()
