🔍 Camera Check

Для перевірки роботи камери можна запустити:

gst-launch-1.0 nvarguscamerasrc ! nvoverlaysink

⚠️ Проблеми, з якими я зіткнувся

❌ Неправильна класифікація об’єктів
Наприклад: Class names: ['bird'], хоча очікував "person".

❌ Невірна інтерпретація вихідних тензорів YOLOv8
Jetson Nano добре працює з YOLOv5, а я використав YOLOv8, через що результати виявились некоректними.

🧩 Реалізація

Створив клас TRTDetector та TRTResults, які працюють подібно до ultralytics на ПК.

Клас приймає frame та параметр conf=0.3, де conf — це поріг впевненості моделі.

📉 Поточний статус проекту

Проєкт було зупинено через слабку продуктивність Jetson Nano.
Основна проблема — невірна інтерпретація вихідних тензорів YOLOv8.
👉 Рішення: замінити YOLOv8 на YOLOv5, оскільки вона краще адаптована під Jetson Nano.

📂 Основні файли

camera.py — потрібно налаштувати свій camera pipeline.

⚡ Вимоги

JetPack 4.6

TensorRT (перевірити сумісну версію для конкретної збірки)
------------------------------------------------------------------------------------------
Camera Check

To test the camera, run:

gst-launch-1.0 nvarguscamerasrc ! nvoverlaysink


⚠️ Issues Encountered

❌ Incorrect object classification
Example: Class names: ['bird'], while the expected output was "person".

❌ Wrong interpretation of YOLOv8 output tensors
Jetson Nano works well with YOLOv5, but I used YOLOv8, which caused incorrect results.

🧩 Implementation

Created two classes: TRTDetector and TRTResults, designed to work similarly to Ultralytics on PC.

The class accepts a frame and a conf=0.3 parameter, where conf is the model confidence threshold.

📉 Current Project Status

The project was paused due to the limited performance of Jetson Nano.
The main issue is the incorrect interpretation of YOLOv8 output tensors.

👉 Solution: Replace YOLOv8 with YOLOv5, since it is better optimized for Jetson Nano.

📂 Main Files

camera.py — requires configuration of your camera pipeline.

⚡ Requirements

JetPack 4.6

TensorRT (check compatible version for your specific build)
