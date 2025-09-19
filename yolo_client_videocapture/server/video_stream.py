import cv2
from threading import Thread 

class CameraStream:
    def __init__(self, src='http://192.168.137.21:7777/video_feed'): # замініть на ваш URL камери
        self.cap = cv2.VideoCapture(src)
        if not self.cap.isOpened():
            raise RuntimeError("❌ Не вдалося відкрити камеру!")

        self.ret, self.frame = self.cap.read()
        self.stopped = False

        self.thread = Thread(target=self.update, daemon=True)
        self.thread.start()

    def update(self):
        while not self.stopped: 
            self.ret, self.frame = self.cap.read()

    def read(self):
        return self.ret, self.frame

    def stop(self):
        self.stopped = True
        self.thread.join()
        self.cap.release()
