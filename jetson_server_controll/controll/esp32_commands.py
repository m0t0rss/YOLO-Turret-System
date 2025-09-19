import serial
import time
import json

class ESP32Communicator:
    def __init__(self):
        self.ser = serial.Serial("/dev/ttyTHS1", baudrate=115200, timeout=0.1)
        time.sleep(2)  # Чекаємо ініціалізацію
    
    def send_data(self, data_dict):
        try:
            json_str = json.dumps(data_dict)
            self.ser.write((json_str + "\n").encode())
            print(f"📤 Відправлено на ESP32: {json_str}")
        except Exception as e:
            print(f"❌ Помилка відправки: {e}")
    
    def close(self):
        self.ser.close()

