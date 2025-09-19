import socket
import json
import time

def start_client(shared_list):
    UDP_IP = "192.168.137.21" # IP адреса сервера
    UDP_PORT = 6666
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    
    while True:
        if shared_list:
            data = shared_list[-1]  # беремо останню команду
            message = json.dumps(data).encode('utf-8')
            sock.sendto(message, (UDP_IP, UDP_PORT))
            #print(f"📤 Відправлено команду: {data}", flush=True)
        time.sleep(0.5)
