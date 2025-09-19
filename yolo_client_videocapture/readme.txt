📡 YOLO Turret Client
🔌 IP-адреси

Jetson Nano: 192.168.137.21

Asus ROG (ПК): 192.168.137.1

🚀 Запуск клієнта

Спочатку запустіть на Jetson Nano файл stream_camera_jetson/main.py, який стрімить відеопотік.

Далі запустити  на клієнті yolo_client_turel  main.py

🧩 Основні модулі

detection.py – фільтрує bounding box-и, залишаючи лише ті, що відповідають target класу (вказується у ultis/config.py).
Також малює червоне коло в центрі боксу.

FOV (Field of View)
Використовується Raspberry Pi Camera Module V2 із кутом огляду:

по горизонталі ~62.2°

по вертикалі ~48.8°

Це дозволяє розрахувати, на скільки градусів мають повернутись серводвигуни по осях X/Y, щоб:

камера навелася на об’єкт

центр зображення співпав із центром виявленого об’єкта

data/ – зберігає координати та час, коли був виявлений об’єкт.

model – в ultis/config.py можна змінювати модель (наприклад, yolov8n → yolov8x).

server – отримує відеопотік за адресою:

http://192.168.137.21:7777/video_feed

і ми вже працюєм  frame , ret  формать який підходить yolo


і відправляє координати (враховуючи FOV) у JSON-форматі (в моєму випадку – назад на Jetson Nano).

⚡ Вимоги

Python 3.10

CUDA (NVIDIA GPU) – на CPU працює дуже повільно, бажано використовувати GPU.


🔮 Future Updates

🔧 Compile YOLOv8x to TensorRT .engine format – для значно швидшої роботи на Jetson Nano / GPU.

📺 Оптимізація відеопотоку (stream) – зараз інколи падає:

можлива проблема в коді (програмна частина)

або слабкий/дешевий Wi-Fi адаптер.

------------------------------------------------------------------------------------------------------------------

📡 YOLO Turret Client
🔌 IP Addresses

Jetson Nano: 192.168.137.21

Asus ROG (PC): 192.168.137.1

🚀 Client Launch

First, run stream_camera_jetson/main.py on Jetson Nano to start video streaming.

Then run main.py in yolo_client_turel on the client side.

🧩 Main Modules

detection.py – filters bounding boxes, leaving only those matching the target class (defined in ultis/config.py).
Also draws a red circle at the center of the detected bounding box.

🎥 FOV (Field of View)

Using Raspberry Pi Camera Module V2 with the following FOV:

Horizontal: ~62.2°

Vertical: ~48.8°

This allows calculation of how many degrees the servos should rotate along the X/Y axes so that:

the camera points at the detected object

the image center aligns with the object’s bounding box center

data/ – stores coordinates and timestamps when an object was detected.

model – can be changed in ultis/config.py (e.g., yolov8n → yolov8x).

server – receives the video stream at:
http://192.168.137.21:7777/video_feed

From here we process frame and ret in a YOLO-compatible format,
then send the calculated coordinates (considering FOV) in JSON format (in this case, back to the Jetson Nano).

⚡ Requirements

Python 3.10

CUDA (NVIDIA GPU) – running on CPU is very slow, GPU is highly recommended.

🔮 Future Updates

🔧 Compile YOLOv8x to TensorRT .engine format – for significantly faster performance on Jetson Nano / GPU.

📺 Optimize video streaming – currently unstable:

could be a software issue (code-related)

or a weak/cheap Wi-Fi adapter.