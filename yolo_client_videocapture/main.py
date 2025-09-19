import cv2
import gc
import logging
import multiprocessing
from multiprocessing import Process, Manager

from ultralytics import YOLO

from utils.config import MODEL_PATH, TARGET_CLASSES
from server.video_stream import CameraStream
from core.detection import ObjectDetection
from server.send_commands import start_client
from core.interface import draw_interface
from core.canculate_FOV import calculate_fov_deviation

logging.basicConfig(level=logging.DEBUG)


def initialize_components():
    """Ініціалізація YOLO моделі, відеопотоку та детектора."""
    try:
        model = YOLO(MODEL_PATH)
        cap = CameraStream()
        detector = ObjectDetection(model, TARGET_CLASSES)
        
        return model, cap, detector
    except Exception as e:
        logging.error(f"❌ Помилка при ініціалізації компонентів: {e}")
        raise


def process_frame(frame, model, detector, prev_time, shared_list):
    """Обробка одного кадру: детекція, інтерфейс, розрахунок команд."""
    results = model.predict(frame, conf=0.6, imgsz=480, verbose=False)[0] # Детекція об'єктів
    center_x, center_y = detector.draw_center(frame, results) # Малюємо центр об'єкта
    prev_time = draw_interface(frame, prev_time) # Малюємо інтерфейс
    command = calculate_fov_deviation(center_x, center_y, frame) # Розрахунок команди
    shared_list.append(command)
    return results, prev_time


def main():
    try:
        model, cap, detector = initialize_components()

        manager = Manager()
        shared_list = manager.list()

        server_process = Process(target=start_client, args=(shared_list,))
        server_process.start()

        prev_time = 0 # для FPS

        while True:
            ret, frame = cap.read()
            if not ret:
                logging.warning("❌ Кадр не зчитано main.py")
                break

            results, prev_time = process_frame(frame, model, detector, prev_time, shared_list)

            cv2.imshow("Camera", results.plot())
            if cv2.waitKey(5) & 0xFF == 27:
                break

    except KeyboardInterrupt:
        logging.info("🛑 Зупинено вручну")
    except Exception as e:
        logging.error(f"❌ Помилка в основному циклі: {e}")
    finally:
        logging.info("🧹 Завершення...")
        cleanup(cap, server_process, shared_list)


def cleanup(cap, server_process, shared_list):
    """Завершення роботи: зупинка процесів, очищення ресурсів."""
    shared_list.append("STOP")  # Позначка для сервера
    server_process.join(timeout=2)
    if server_process.is_alive():
        server_process.terminate()

    cap.stop()
    cv2.destroyAllWindows()
    gc.collect()


if __name__ == "__main__":
    multiprocessing.set_start_method('spawn')
    main()