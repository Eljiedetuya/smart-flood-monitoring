import serial
import requests

ser = serial.Serial('COM4', 115200)

while True:

    try:

        line = ser.readline().decode(errors="ignore").strip()

        if not line:
            continue

        # Ignore text messages
        if not line.isdigit():
            print("Skipped:", line)
            continue

        water_level = int(line)

        if water_level < 500:
            status = "SAFE"

        elif water_level < 1500:
            status = "WARNING"

        else:
            status = "DANGER"

        data = {
            "water_level": water_level,
            "status": status
        }

        requests.post(
            "http://127.0.0.1:5000/update",
            json=data
        )

        print(data)

    except Exception as e:
        print("Error:", e)