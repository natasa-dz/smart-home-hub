import threading
from simulators.uds import run_uds_simulator
import time
import json
import paho.mqtt.client as mqtt

def uds_callback(distance, mqtt_topic, daemon, simulated, device_name, pi, motion_handler = None):
    t = time.localtime()
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S', t)
    # Prepare the message payload
    message = {
        "timestamp": timestamp,
        "distance": round(distance, 2),
        "simulated": simulated,
        "device": device_name,
        "pi": pi
    }

    daemon.add_data(message, mqtt_topic)

    

def run_uds(settings, threads, stop_event, daemon, motion_handler = None):
    mqtt_topic = settings['topic']
    device_name = settings['name']
    pi = settings['pi']
    
    if settings['simulated']:
        uds_thread = threading.Thread(target=run_uds_simulator, args=(2, uds_callback, stop_event, mqtt_topic, daemon, device_name, pi, motion_handler))
        uds_thread.start()
        threads.append(uds_thread)
    else:
        from simulation.sensors.uds import UltrasonicSensor, run_uds_loop
        uds = UltrasonicSensor(settings['trigger_pin'], settings['echo_pin'])
        uds_thread = threading.Thread(target=run_uds_loop, args=(uds, 2, uds_callback, stop_event, mqtt_topic, daemon, device_name, pi))
        uds_thread.start()
        threads.append(uds_thread)