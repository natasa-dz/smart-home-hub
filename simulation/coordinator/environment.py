class EnvironmentDisplayHandler:
    def __init__(self):
        self.latest_data = {}

    def handle_dht(self, message):
        # Čuvamo poslednje podatke za pi ili device
        key = message.get("pi") or message.get("device")
        self.latest_data[key] = {
            "temperature": message.get("temperature"),
            "humidity": message.get("humidity")
        }

    def handle_lcd(self, message):
        key = message.get("pi") or message.get("device")
        if message.get("state") == "DISPLAY_ON" and key in self.latest_data:
            # Vraćamo spojene podatke
            message.update(self.latest_data[key])
        return message
