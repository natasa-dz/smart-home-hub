import threading
import time
import json
import paho.mqtt.client as mqtt

class SensorDaemon:
    def __init__(self, mqtt_client, batch_interval):
        self.batch_data = []  # Za batch slanje
        self.batch_lock = threading.Lock()  # Mutex za batch podatke
        self.mqtt_client = mqtt_client
        self.batch_interval = batch_interval


    def send_batch(self):
        """Slanje batch podataka putem MQTT."""
        while True:
            with self.batch_lock:
                if self.batch_data:
                    for topic, data in self.batch_data:
                        result = self.mqtt_client.publish(topic, json.dumps(data))   #FIXME: izmeni ovo da radi kako 
                                                                                        #FIXME:  treba kad odradis button
                        if result.rc == mqtt.MQTT_ERR_SUCCESS:
                            print("Message successfully published!")
                        else:
                            print(f"Failed to publish message. Error code: {result.rc}")

                    # Isprazni batch nakon slanja
                    self.batch_data.clear()

            time.sleep(self.batch_interval)  # Default batch interval


    def add_data(self, message, topic):
        with self.batch_lock:
            self.batch_data.append((topic, message))
            print(self.batch_data)
            print("\n\n")


    def start(self):
        
        # Pokretanje niti za slanje batch podataka
        batch_thread = threading.Thread(target=self.send_batch, daemon=True)
        batch_thread.start()

        # Drži glavnu nit aktivnom
        try:        #FIXME: proveri ovo takodje ovaj try i while petlje
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("Exiting...")

