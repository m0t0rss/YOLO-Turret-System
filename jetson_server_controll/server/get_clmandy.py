# server.py (на Jetson)
import socket
import json

def start_server(shared_list):
    UDP_IP = "0.0.0.0"
    PORT = 6666

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((UDP_IP, PORT))

    print(f"📡 Сервер слухає на порті {PORT}...")

    while True:
        data, addr = sock.recvfrom(1024)
        try:
            command = json.loads(data.decode('utf-8'))
            shared_list.append(command)
        except json.JSONDecodeError:
            print("❌ Не вдалося розпарсити JSON")
        


