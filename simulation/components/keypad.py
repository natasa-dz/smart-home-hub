import threading
import time
from simulators.keypad import run_keypad_simulator  # Adjust import path as needed
import paho.mqtt.client as mqtt
import json


def keypad_callback(key, mqtt_topic, daemon, simulated):
    """Callback to process the key press."""
    t = time.localtime()
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S', t)

    message = {
        "timestamp": timestamp,
        "key": key,
        "simulated": simulated
    }
    daemon.add_data(message, mqtt_topic)



def run_keypad(settings, threads, stop_event, daemon):
    mqtt_topic = settings['topic']
    
    if settings['simulated']:
        keypad_thread = threading.Thread(target=run_keypad_simulator, args=(2, keypad_callback, stop_event, mqtt_topic, daemon))
        keypad_thread.start()
        threads.append(keypad_thread)
    else:
        from simulation.sensors.keypad import run_keypad_loop, Keypad
        keypad = Keypad(settings['row_pins'], settings['col_pins'], settings['characters'])
        keypad_thread = threading.Thread(target=run_keypad_loop, args=(keypad, 2, keypad_callback, stop_event, mqtt_topic, daemon))
        keypad_thread.start()
        threads.append(keypad_thread)
