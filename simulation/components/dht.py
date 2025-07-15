import threading
import time
import paho.mqtt.client as mqtt
import json
from simulators.dht import run_dht_simulator


def dht_callback(humidity, temperature, code, mqtt_topic, daemon, simulated, device_name, pi, env_handler=None):
    t = time.localtime()
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S', t)
    
    # Prepare the message payload
    message = {
        "timestamp": timestamp,
        "code": code,
        "temperature": temperature,
        "humidity": humidity,
        "simulated": simulated,
        "device": device_name,
        "pi": pi
    }

    env_handler.handle_dht(message)
    daemon.add_data(message, mqtt_topic)





def run_dht(settings, threads, stop_event, daemon, env_handler = None):
        mqtt_topic = settings['topic']
        device_name = settings['name']
        pi = settings['pi']

        if settings['simulated']:
            dht1_thread = threading.Thread(target = run_dht_simulator, args=(2, dht_callback, stop_event, mqtt_topic, daemon, device_name, pi, env_handler))
            dht1_thread.start()
            threads.append(dht1_thread)
        else:
            from simulation.sensors.dht import run_dht_loop, DHT
            dht = DHT(settings['pin'])
            dht1_thread = threading.Thread(target=run_dht_loop, args=(dht, 2, dht_callback, stop_event, mqtt_topic, daemon, device_name, pi))
            dht1_thread.start()
            threads.append(dht1_thread)