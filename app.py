import os
import tempfile

import cv2
import numpy as np
import streamlit as st
from PIL import Image
from ultralytics import YOLO

st.title("YOLO26n Object Detect app")
model = YOLO("yolo26n.pt")
choice = st.selectbox("Choose input", ["Image", "Video", "Camera"])

def detect(frame):
    result = model(frame, conf=0.5, verbose=False)[0]
    return cv2.cvtColor(result.plot(), cv2.COLOR_BGR2RGB)

if choice == "Image":
    file = st.file_uploader("Upload an image", type=["jpg", "png", "jpeg"])
    if file and st.button("Detect"):
        image = np.array(Image.open(file))
        st.image(detect(image))

elif choice == "Video":
    file = st.file_uploader("Upload a video", type=["mp4", "avi", "mov"])
    if file and st.button("Detect "):
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp4") as temp:
            temp.write(file.read())
            video = cv2.VideoCapture(temp.name)

        display = st.empty()
        while True:
            ok, frame = video.read()
            if not ok:
                break
            display.image(detect(frame))

        video.release()
        os.remove(temp.name)
        st.success("Done")

else:
    if st.button("Start my camera"):
        camera = cv2.VideoCapture(0)
        display = st.empty()

        while camera.isOpened():
            ok, frame = camera.read()
            if not ok:
                break
            display.image(detect(frame))

        camera.release()
