import threading
import time
import paho.mqtt.client as mqtt
import json
from simulators.buzz import run_buzzer_simulator


# def buzz_callback(state):
#     """Callback to process the buzzer state."""
#     t = time.localtime()
#     print("=" * 20+" BUZZER SIMULATION "+"=" * 20)
#     print(f"Timestamp: {time.strftime('%H:%M:%S', t)}")
#     print(f"BUZZER state: {state}\n")

def buzz_callback(state, mqtt_client, mqtt_topic):
    """Callback to process the buzzer state."""
    t = time.localtime()
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S', t)
    
    # Prepare the message payload
    message = {
        "timestamp": timestamp,
        "buzz_state": state
    }

     # Publish the message to the MQTT topic
    result = mqtt_client.publish(mqtt_topic, json.dumps(message))
    if result.rc == mqtt.MQTT_ERR_SUCCESS:
        print("Message successfully published!")
    else:
        print(f"Failed to publish message. Error code: {result.rc}")
    # Optional: Print for debugging
    print(f"Published to MQTT: {message}")


def run_buzzer(settings, threads, stop_event, mqtt_client, mqtt_topic):
        if settings['simulated']:
            # print("\nStarting buzzer simulator")
            dht1_thread = threading.Thread(target = run_buzzer_simulator, args=(2, buzz_callback, stop_event, mqtt_client, mqtt_topic))
            dht1_thread.start()
            threads.append(dht1_thread)
            # print("\nBuzzer simulator started")
        else:
            from simulation.sensors.buzz import run_buzzer_loop, Buzzer
            # print("Starting buzzer loop")
            buzzer = Buzzer(settings['pin'])
            buzzer_thread = threading.Thread(target=run_buzzer_loop, args=(buzzer, 2, buzz_callback, stop_event, mqtt_client, mqtt_topic))
            buzzer_thread.start()
            threads.append(buzzer_thread)
            # print("Buzzer loop started")