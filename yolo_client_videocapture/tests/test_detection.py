
import numpy as np
from core.detection import ObjectDetection

def test_draw_center_detects_object(monkeypatch):
    # 🔧 Мокаємо model
    fake_model = type("FakeModel", (), {})()
    fake_model.names = {0: "person"}

    # 🎯 Мета — розпізнати "person"
    target_classes = ["person"]
    detector = ObjectDetection(fake_model, target_classes)

    # 🟩 Фейкове зображення
    frame = np.zeros((480, 640, 3), dtype=np.uint8)

    # 🧱 Мокаємо коробку
    class FakeBox:
        def __init__(self):
            self.cls = 0
            self.xyxy = [[100, 150, 200, 250]]

    class FakeResult:
        def __init__(self):
            self.boxes = [FakeBox()]

    results = [FakeResult()]

    # 💬 Підмінимо log_object_position, щоб не викликав реальну базу
    monkeypatch.setattr("core.detection.log_object_position", lambda x, y, status: None)

    # ▶️ Виклик
    center_x, center_y = detector.draw_center(frame, results)

    # ✅ Перевірка
    assert center_x == 150  # (100+200)//2
    assert center_y == 200  # (150+250)//2
