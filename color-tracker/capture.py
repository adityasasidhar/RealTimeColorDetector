# capture.py
import cv2
from threading import Thread

class CameraStream:
    def __init__(self, src=0, width=None):
        self.src = src
        self.cap = cv2.VideoCapture(src)
        if width is not None:
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
        self.grabbed, self.frame = self.cap.read()
        self.stopped = False

    def start(self):
        Thread(target=self.update, daemon=True).start()
        return self

    def update(self):
        while not self.stopped:
            self.grabbed, self.frame = self.cap.read()
            if not self.grabbed:
                self.stop()

    def read(self):
        return self.frame.copy() if self.frame is not None else None

    def stop(self):
        self.stopped = True
        try:
            self.cap.release()
        except:
            pass
