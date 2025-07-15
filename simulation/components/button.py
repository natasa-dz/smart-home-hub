import threading
import time
import json
from simulators.button import run_button_simulator
import paho.mqtt.client as mqtt


def button_callback(button_state, door_state, mqtt_topic, daemon, simulated, device_name, pi, alarm_manager = None):
    """
    Callback to process the button (door sensor) state and send it via MQTT.

    Args:
        button_state (str): Current button state ("PRESSED"/"RELEASED").
        door_state (str): Current door state ("OPEN"/"CLOSED").
        mqtt_topic (str): MQTT topic to publish messages.
    """
    t = time.localtime()
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S', t)

    # Prepare the message payload
    message = {
        "timestamp": timestamp,
        "button_state": button_state,
        "door_state": door_state,
        "simulated": simulated,
        "device": device_name,
        "pi": pi    
    }
    
    if alarm_manager:
        alarm_manager.handle_door_state(device_name, button_state)
    
    daemon.add_data(message, mqtt_topic)



def run_button(settings, threads, stop_event, daemon, alarm_manager = None):
    """
    Run the button loop or simulator based on the settings.

    Args:
        settings (dict): Configuration for the button, e.g., {'simulated': True, 'pin': 18}.
        threads (list): List to store active threads.
        stop_event (threading.Event): Event to signal thread termination.
    """
    mqtt_topic = settings['topic']
    device_name = settings['name']
    pi = settings['pi']
    if settings['simulated']:
        button_thread = threading.Thread(target=run_button_simulator, args=(2, button_callback, stop_event, mqtt_topic, daemon, device_name, pi, alarm_manager))
        button_thread.start()
        threads.append(button_thread)
    else:
        from simulation.sensors.button import DoorSensor, run_button_loop
        sensor = DoorSensor(settings['pin'])
        button_thread = threading.Thread(target=run_button_loop, args=(sensor, 0.2, button_callback, stop_event, mqtt_topic, daemon, device_name, pi))
        button_thread.start()
        threads.append(button_thread)
