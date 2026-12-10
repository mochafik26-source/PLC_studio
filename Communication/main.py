
import requests
from src.core.readValue import Read

def Communication():

    ESP_IP = "192.168.1.175"

    PinsTrue, PinsFalse = Read()

    data = {
        "True": PinsTrue,
        "False": PinsFalse
    }

    response = requests.post(
        f"http://{ESP_IP}/data",
        json=data,
        timeout=3
    )

    print(response.text)
