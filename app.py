import streamlit as st
import os
import cv2
from ultralytics import YOLO

st.title("OBJECT TRACKING SYSTEM")

file = st.file_uploader("Uplod Video")

if file:
 data = file.read()
 with open('temp.mp4','wb') as f:
  f.write(data)

 cap = cv2.VideoCapture('temp.mp4')

 if cap:
  model = YOLO('yolov8n.pt')
  frame_destroyer = st.empty()
  ret = True

  while ret:
   ret,frame = cap.read()
   if ret:
    result = model.track(frame)
    result_frame = result[0].plot()
    img = cv2.cvtColor(result_frame,cv2.COLOR_BGR2RGB)

    frame_destroyer.image(img)