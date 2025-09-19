import cv2
from data.base_data import log_object_position  

class ObjectDetection:
    def __init__(self, model, target_classes):
        self.model = model
        self.target_classes = target_classes

    def draw_center(self, frame, results):
        """Малює центр об'єкта та повертає його координати."""
        for result in results:
            for box in result.boxes:
                cls = int(box.cls)
                object_name = self.model.names[cls]
                
                if object_name in self.target_classes:
                    center_x, center_y = self._calculate_center(box)
                    
                    # 💾 Зберігаємо координати в базу
                    log_object_position(center_x, center_y, status="found")
                    
                    self._draw_on_frame(frame, center_x, center_y, object_name)
                    return center_x, center_y

        return None, None  # Якщо об'єкт не знайдено

    def _calculate_center(self, box):
        """Обчислює координати центру об'єкта."""
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        center_x = (x1 + x2) // 2
        center_y = (y1 + y2) // 2
        return center_x, center_y

    def _draw_on_frame(self, frame, center_x, center_y, object_name):
        """Малює центр об'єкта та текст на кадрі."""
        cv2.circle(frame, (center_x, center_y), 10, (0, 0, 255), 2)
        cv2.putText(frame, f"{object_name}: x={center_x}, y={center_y}",
                    (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)