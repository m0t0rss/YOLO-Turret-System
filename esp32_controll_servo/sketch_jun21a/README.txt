Smooth Incremental Servo Control for ESP32
This project provides a smooth, incremental control system for two servos (X and Y axis) using an ESP32,
 with commands received via UART in JSON format. It supports:

   Smooth step-by-step movement with adjustable speed (delayBetweenSteps).

   Optional inversion of servo movement directions.

   "Shot" control via a dedicated pin (e.g., trigger or relay).

    Debug output over USB serial for monitoring received angles and movement.

Servos are moved incrementally to the target position, preventing jerky motion and allowing fine control. 
The project is ideal for camera gimbals, turrets, or other precision pointing systems.

data what wait esp {"angle_x": 10 ,"angle_y":45.2,"delay":15,"shot":False}

mos module most 3.3v logica 
