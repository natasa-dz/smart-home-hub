import threading
import time
import paho.mqtt.client as mqtt
import json
from simulators.dht import run_dht_simulator


# def dht_callback(humidity, temperature, code):
#     t = time.localtime()
#     print("=" * 20+" DHT SIMULATION "+"=" * 20)
#     print(f"Timestamp: {time.strftime('%H:%M:%S', t)}")
#     print(f"Code: {code}")
#     print(f"Humidity: {humidity}%")
#     print(f"Temperature: {temperature}°C\n")

def dht_callback(humidity, temperature, code, mqtt_topic, daemon):
    t = time.localtime()
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S', t)
    
    # Prepare the message payload
    message = {
        "timestamp": timestamp,
        "code": code,
        "temperature": temperature,
        "humidity": humidity
    }

    daemon.add_data(message, mqtt_topic)




def run_dht(settings, threads, stop_event, daemon):
        mqtt_topic = settings['topic']

        if settings['simulated']:
            # print("\nStarting dht1 simulator")
            dht1_thread = threading.Thread(target = run_dht_simulator, args=(2, dht_callback, stop_event, mqtt_topic, daemon))
            dht1_thread.start()
            threads.append(dht1_thread)
            # print("\nDht1 simulator started")
        else:
            from simulation.sensors.dht import run_dht_loop, DHT
            # print("Starting dht1 loop")
            dht = DHT(settings['pin'])
            dht1_thread = threading.Thread(target=run_dht_loop, args=(dht, 2, dht_callback, stop_event, mqtt_topic, daemon))
            dht1_thread.start()
            threads.append(dht1_thread)
            # print("Dht1 loop started")