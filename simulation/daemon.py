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
        """Send batch data using MQTT."""
        while True:
            with self.batch_lock:
                if self.batch_data:
                    for topic, data in self.batch_data:
                        self.mqtt_client.publish(topic, json.dumps(data))
                        # result = self.mqtt_client.publish(topic, json.dumps(data))
                    #     if result.rc == mqtt.MQTT_ERR_SUCCESS:
                    #         print("Message successfully published!")
                    #     else:
                    #         print(f"Failed to publish message. Error code: {result.rc}")

                    # Empty batch after sending it
                    print("Batch size: ", len(self.batch_data))
                    print("="*20 + "BATCH DATA JUST SENT" + "="*20)
                    print(self.batch_data)
                    print("="*50 + "\n\n")

                    self.batch_data.clear()
        
            time.sleep(self.batch_interval)  # Default batch interval


    def add_data(self, message, topic):
        with self.batch_lock:
            self.batch_data.append((topic, message))


    def start(self):
        
        # Start thread to send batch data
        batch_thread = threading.Thread(target=self.send_batch, daemon=True)
        batch_thread.start()

