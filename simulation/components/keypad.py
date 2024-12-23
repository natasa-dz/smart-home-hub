import threading
import time
from simulators.keypad import run_keypad_simulator  # Adjust import path as needed
import paho.mqtt.client as mqtt
import json


# def keypad_callback(key):
#     """Callback to process the key press."""
#     t = time.localtime()
#     print("=" * 20+" KEYPAD SIMULATION "+"=" * 20)
#     print(f"Timestamp: {time.strftime('%H:%M:%S', t)}")
#     print(f"Key pressed: {key}\n")

def keypad_callback(key, mqtt_topic, daemon):
    """Callback to process the key press."""
    t = time.localtime()
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S', t)

    message = {
        "timestamp": timestamp,
        "key": key
    }
    daemon.add_data(message, mqtt_topic)



def run_keypad(settings, threads, stop_event, daemon):
    mqtt_topic = settings['topic']
    
    if settings['simulated']:
        # print("\nStarting keypad simulator")
        keypad_thread = threading.Thread(target=run_keypad_simulator, args=(2, keypad_callback, stop_event, mqtt_topic, daemon))
        keypad_thread.start()
        threads.append(keypad_thread)
        # print("\nKeypad simulator started")
    else:
        from simulation.sensors.keypad import run_keypad_loop, Keypad
        # print("Starting keypad loop")
        keypad = Keypad(settings['row_pins'], settings['col_pins'], settings['characters'])
        keypad_thread = threading.Thread(target=run_keypad_loop, args=(keypad, 2, keypad_callback, stop_event, mqtt_topic, daemon))
        keypad_thread.start()
        threads.append(keypad_thread)
        # print("Keypad loop started")
