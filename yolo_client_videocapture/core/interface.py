import cv2
import time

def draw_interface(frame, prev_time):
    """Малює інтерфейс на кадрі та розраховує FPS."""
    height, width = frame.shape[:2]
    center_x, center_y = width // 2, height // 2

    # Малюємо лінії
    _draw_lines(frame, center_x, center_y)

    # Розрахунок FPS
    current_time = time.time()
    fps = min(1 / (current_time - prev_time), 60) if prev_time > 0 else 0  # Обмеження FPS до 60
    prev_time = current_time

    # Відображення FPS
    cv2.putText(frame, f"FPS: {fps:.0f}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
    return prev_time

def _draw_lines(frame, center_x, center_y):
    """Малює лінії на кадрі."""
    cv2.line(frame, (center_x - 40, center_y), (center_x + 40, center_y), (0, 255, 0), 1)
    cv2.line(frame, (center_x, center_y - 40), (center_x, center_y + 40), (0, 255, 0), 1)