import requests
from src.core.readValue import Read

def Communication():

    ESP_IP = "192.168.1.175"



    data = {
        "0":["INPUT","DIGITAL", "21", "HIGH"],
        "1":["OUTPUT", "DIGITAL", "5", "HIGH"],
        "2":["INPUT", "DIGITAL", "21", "LOW"],
        "3":["OUTPUT", "DIGITAL", "5", "LOW"]
    }

    response = requests.post(
        f"http://{ESP_IP}/data",
        json=data,
        timeout=3
    )

    print(response.text)

