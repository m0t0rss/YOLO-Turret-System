# tests/test_movement.py

from controll.esp32_commands import send_loop
import time

commands = ["UP", "DOWN", "LEFT", "RIGHT"]

for cmd in commands:
    print(f"➡️ Sending command: {cmd}")
    send_loop(cmd)
    time.sleep(1)
