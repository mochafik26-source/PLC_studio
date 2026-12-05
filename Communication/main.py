import socket
from src.core.readValue import Read

def Communication():
    print("working")
    ESP_IP = "192.168.1.176"  # Replace with ESP32 IP
    PORT = 5000

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((ESP_IP, PORT))

    print("Connected to ESP32")
    Pins = Read()
    for i in Pins:
        client.sendall((i + "\n").encode())



    client.close()
