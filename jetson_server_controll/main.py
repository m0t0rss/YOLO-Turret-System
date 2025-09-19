import time
import logging
import multiprocessing
from server.get_clmandy import start_server
from server.stream_server import run_flask_server
from controll.esp32_commands import ESP32Communicator

def main():
    logging.basicConfig(level=logging.INFO)
    manager = multiprocessing.Manager()
    shared_list = manager.list()

    # Ініціалізуємо зв'язок з ESP32
    esp32 = ESP32Communicator()

    # Запускаємо процеси
    command_proc = multiprocessing.Process(target=start_server, args=(shared_list,))
    command_proc.start()

    flask_proc = multiprocessing.Process(target=run_flask_server)
    flask_proc.start()
    print("🎥 Відеосервер запущено")

    try:
        while True:
            if shared_list:
                command = shared_list.pop(0)
                
                if isinstance(command, dict) and 'angle_x' in command and 'angle_y' in command:
                    print(f"➡️ Обробляємо: {command}")
                    esp32.send_data(command)
                
                elif isinstance(command, dict) and command.get("action") == "STOP":
                    print("🛑 Отримано команду зупинки")
                    break
                
            time.sleep(0.001)  # Мінімальна затримка
            
    except KeyboardInterrupt:
        print("💥 Перервано користувачем")
    finally:
        command_proc.terminate()
        command_proc.join()
        flask_proc.terminate()
        flask_proc.join()
        esp32.close()

if __name__ == "__main__":
    main()