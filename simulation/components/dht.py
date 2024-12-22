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

def dht_callback(humidity, temperature, code, mqtt_client, mqtt_topic):
    t = time.localtime()
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S', t)
    
    # Prepare the message payload
    message = {
        "timestamp": timestamp,
        "code": code,
        "temperature": temperature,
        "humidity": humidity
    }

    result = mqtt_client.publish(mqtt_topic, json.dumps(message))
    if result.rc == mqtt.MQTT_ERR_SUCCESS:
        print("Message successfully published!")
    else:
        print(f"Failed to publish message. Error code: {result.rc}")
    # Optional: Print for debugging
    print(f"Published to MQTT: {message}")



def run_dht(settings, threads, stop_event, mqtt_client, mqtt_topic):
        if settings['simulated']:
            # print("\nStarting dht1 simulator")
            dht1_thread = threading.Thread(target = run_dht_simulator, args=(2, dht_callback, stop_event, mqtt_client, mqtt_topic))
            dht1_thread.start()
            threads.append(dht1_thread)
            # print("\nDht1 simulator started")
        else:
            from simulation.sensors.dht import run_dht_loop, DHT
            # print("Starting dht1 loop")
            dht = DHT(settings['pin'])
            dht1_thread = threading.Thread(target=run_dht_loop, args=(dht, 2, dht_callback, stop_event, mqtt_client, mqtt_topic))
            dht1_thread.start()
            threads.append(dht1_thread)
            # print("Dht1 loop started")