import os
from idlelib.debugger_r import frametable

import ultralytics

import cv2

from ultralytics  import YOLO

def track(path):

    model = YOLO('yolov8n.pt')
    cap = cv2.VideoCapture(path)

    ret = True

    while ret:
        ret,frame = cap.read()


        if ret:

            result = model.track(frame, persist = True)
            result_frame = result[0].plot()

            cv2.imshow('video', result_frame)

            if cv2.waitKey(10) & 0xff ==ord('q'):
                cv2.destroyAllWindows()
                break

    cap.release()
    cv2.destroyAllWindows()
    os.remove('temp.mp4')
