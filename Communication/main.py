import socket

ESP_IP = "192.168.1.175"  # Replace with ESP32 IP
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((ESP_IP, PORT))

print("Connected to ESP32")

while True:
    command = input("Command: ")

    if command == "exit":
        break

    client.sendall((command + "\n").encode())

    response = client.makefile("r").readline().strip()

    print("ESP32:", response)

client.close()
