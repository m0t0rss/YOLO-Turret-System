Проєкт: YOLO Turret System
🖥️ Клієнт: yolo_client_videocapture

Запускається на ПК (у мене GTX 1060).

На відеокарті працює PyTorch, але тільки з:

CUDA 11.8

TensorRT

cuDNN

Для RTX карт налаштування можуть відрізнятись.

🖧 Сервер: jetson_server_controll

Працює на Jetson Nano.

Завдання:

стрімить відеопотік на хост (порт 7777)

отримує координати від клієнта (порт 6666)

Для запуску потрібно:

встановити всі необхідні бібліотеки

мати встановлений TensorRT

⚠️ У моєму випадку в JetPack 4.6 TensorRT не входив, довелось ставити вручну.

⚙️ Контролер: esp32_controll_servo

Завантажується на ESP32 через Arduino IDE.

Керує сервоприводами.

🔄 Потрібно реалізувати зворотній зв’язок від сервоприводів для більш точного позиціонування.
  відео роботи 
  https://youtu.be/6AvGxFFgK4Y
-----------------------------------------------------------------------------------------------------------------------------------------------------------------------

📌 Project: YOLO Turret System

🖥️ Client: yolo_client_videocapture
Runs on a PC (in my case, GTX 1060).

On the GPU, PyTorch works, but only with:

CUDA 11.8

TensorRT

cuDNN

⚠️ For RTX GPUs, the setup may differ.

🖧 Server: jetson_server_controll
Runs on Jetson Nano.

Tasks:

Streams video feed to the host (port 7777)

Receives coordinates from the client (port 6666)

Requirements for running:

All necessary libraries installed

TensorRT installed

⚠️ In my case, JetPack 4.6 did not include TensorRT, so I had to install it manually.

⚙️ Controller: esp32_controll_servo
Runs on ESP32 (flashed via Arduino IDE).

Responsibilities:

Controls the servo motors

🔄 Future improvement:
Implement feedback from the servos for more accurate positioning.
video work:
 https://youtu.be/6AvGxFFgK4Y
