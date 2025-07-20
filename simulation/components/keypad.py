import threading
import time
from simulators.keypad import run_keypad_simulator  # Adjust import path as needed
import paho.mqtt.client as mqtt
import json

pin_buffer = []

def keypad_callback(key, mqtt_topic, daemon, simulated, device_name, pi, alarm_manager=None, mode = "random"):
    """
    Callback to handle key press from keypad. Accumulates 4-digit PIN and processes it.
    """

    global pin_buffer

    t = time.localtime()
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S', t)
    
    message = {
        "timestamp": timestamp,
        "key": key,
        "simulated": simulated,
        "device": device_name,
        "pi": pi
    }

    if mode == "pin" and alarm_manager is not None:

        if key.isdigit():
            pin_buffer.append(key)

            if len(pin_buffer) == 4:
                pin_entry = ''.join(pin_buffer)
                print(f"🔐 Full PIN entered: {pin_entry}")

                alarm_manager.handle_pin_entry(pin_entry)

                pin_buffer.clear()

        elif key == "#":
            print("🔁 Resetting PIN input.")
            pin_buffer.clear()
    else:
        pass


    daemon.add_data(message, mqtt_topic)


def run_keypad(settings, threads, stop_event, daemon, alarm_manager = None, mode = "random"):
    mqtt_topic = settings['topic']
    device_name = settings['name']
    pi = settings['pi']

    if settings['simulated']:
        keypad_thread = threading.Thread(target=run_keypad_simulator, args=(2, keypad_callback, stop_event, mqtt_topic, daemon, device_name, pi, alarm_manager, mode))
        keypad_thread.start()
        threads.append(keypad_thread)
    else:
        from simulation.sensors.keypad import run_keypad_loop, Keypad
        keypad = Keypad(settings['row_pins'], settings['col_pins'], settings['characters'])
        keypad_thread = threading.Thread(target=run_keypad_loop, args=(keypad, 2, keypad_callback, stop_event, mqtt_topic, daemon, device_name, pi))
        keypad_thread.start()
        threads.append(keypad_thread)
