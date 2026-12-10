import socket
from src.core.readValue import Read
import json
def Communication(command):
    ESP_IP = "192.168.1.175"  # Replace with ESP32 IP
    PORT = 5000

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((ESP_IP, PORT))
    message = {
        "command": command,
        "True": [],
        "False": [],
        "Pins": []
    }
    print("Connected to ESP32")
    if command == "Write":
        PinsTrue, PinsFalse = Read()
        for i in PinsTrue:
            message["True"].append(i)
        for i in PinsFalse:
            message["False"].append(i)

    commands = json.dumps(message)
    client.sendall((commands + "\n").encode("utf-8"))




    client.close()
Communication("Write")
