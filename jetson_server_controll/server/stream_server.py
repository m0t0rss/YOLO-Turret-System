# stream_server.py
from flask import Flask, Response
import cv2
import logging

app = Flask(__name__)

# GStreamer pipeline для CSI-камери Jetson rasberry model 2 camera
gst_pipeline = (
    "nvarguscamerasrc ! "
    "video/x-raw(memory:NVMM), width=640, height=480, format=NV12, framerate=30/1 ! "
    "nvvidconv flip-method=0 ! "
    "video/x-raw, format=BGRx ! "
    "videoconvert ! "
    "video/x-raw, format=BGR ! appsink"
)

def generate_frames():
    logging.info("🎥 Спроба відкрити камеру...")
    camera = cv2.VideoCapture(gst_pipeline, cv2.CAP_GSTREAMER)

    if not camera.isOpened():
        logging.error("❌ Камеру не вдалось відкрити. Перевір шлейф або nvargus-daemon.")
        return

    logging.info("✅ Камера успішно відкрита.")

    while True:
        ret, frame = camera.read()
        if not ret:
            logging.warning("⚠️ Кадр не зчитано. Можлива помилка зв’язку з камерою.")
            continue

        ret, buffer = cv2.imencode('.jpg', frame)
        if not ret:
            logging.warning("⚠️ Не вдалося закодувати кадр.")
            continue

        frame = buffer.tobytes()

        yield (
            b'--frame\r\n'
            b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n'
        )

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/')
def index():
    return "<h1>Streaming з Jetson</h1><img src='/video_feed'>"

# 🟢 для multiprocessing або окремого імпорту
def run_flask_server():
    logging.basicConfig(level=logging.INFO)
    try:
        logging.info("🚀 Старт Flask сервера...")
        app.run(host='0.0.0.0', port=7777, threaded=True, debug=False)
    except Exception as e:
        logging.exception(f"❌ Помилка при запуску Flask: {e}")
