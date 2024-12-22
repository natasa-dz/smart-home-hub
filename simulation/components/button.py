import threading
import time
import json
from simulators.button import run_button_simulator
import paho.mqtt.client as mqtt



# def button_callback(button_state, door_state):
#     """Callback to process the button (door sensor) state."""
#     t = time.localtime()
#     print("=" * 20+" BUTTON SIMULATION "+"=" * 20)
#     print(f"Timestamp: {time.strftime('%H:%M:%S', t)}")
#     print(f"BUTTON state: {button_state}")
#     #print(f"DOOR state: {door_state}\n")

def button_callback(button_state, door_state, mqtt_client, mqtt_topic):
    """
    Callback to process the button (door sensor) state and send it via MQTT.

    Args:
        button_state (str): Current button state ("PRESSED"/"RELEASED").
        door_state (str): Current door state ("OPEN"/"CLOSED").
        mqtt_client (mqtt.Client): MQTT client to send messages.
        mqtt_topic (str): MQTT topic to publish messages.
    """
    t = time.localtime()
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S', t)
    
    # Prepare the message payload
    message = {
        "timestamp": timestamp,
        "button_state": button_state,
        "door_state": door_state
    }
    
    # Publish the message to the MQTT topic
    result = mqtt_client.publish(mqtt_topic, json.dumps(message))
    if result.rc == mqtt.MQTT_ERR_SUCCESS:
        print("Message successfully published!")
    else:
        print(f"Failed to publish message. Error code: {result.rc}")
    # Optional: Print for debugging
    print(f"Published to MQTT: {message}")



def run_button(settings, threads, stop_event, mqtt_client, mqtt_topic):
    """
    Run the button loop or simulator based on the settings.

    Args:
        settings (dict): Configuration for the button, e.g., {'simulated': True, 'pin': 18}.
        threads (list): List to store active threads.
        stop_event (threading.Event): Event to signal thread termination.
    """
    if settings['simulated']:
        # print("\nStarting button simulator")
        button_thread = threading.Thread(target=run_button_simulator, args=(2, button_callback, stop_event, mqtt_client, mqtt_topic))
        button_thread.start()
        threads.append(button_thread)
        # print("\nButton simulator started")
    else:
        from simulation.sensors.button import DoorSensor, run_button_loop
        # print("KRECEMO SA BUTTON LOOPOM")
        sensor = DoorSensor(settings['pin'])
        button_thread = threading.Thread(target=run_button_loop, args=(sensor, 0.2, button_callback, stop_event, mqtt_client, mqtt_topic))
        button_thread.start()
        threads.append(button_thread)
        # print("Button loop started")
