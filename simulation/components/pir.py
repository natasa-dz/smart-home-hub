import threading
import time
import paho.mqtt.client as mqtt
import json
from simulators.pir import run_pir_simulator

# def pir_callback(state):
#     """
#     Handle the motion state detected by the PIR sensor.
#     Args:
#         state (str): "MOTION" or "NO MOTION".
#     """
#     t = time.localtime()
#     print("=" * 20+" PIR SIMULATION "+"=" * 20)
#     print(f"Timestamp: {time.strftime('%H:%M:%S', t)}")
#     print(f"PIR Sensor State: {state}")

# def dpir_callback(state, mqtt_client, mqtt_topic):
#     """
#     Handle the motion state detected by the PIR sensor.
#     Args:
#         state (str): "MOTION" or "NO MOTION".
#     """
#     t = time.localtime()
#     print("=" * 20+" PIR SIMULATION "+"=" * 20)
#     print(f"Timestamp: {time.strftime('%H:%M:%S', t)}")
#     door_state = "OPEN " if state == "MOTION" else "CLOSED"
#     print(f"PIR Sensor State: {state}")
#     print(f"DOOR STATE: {door_state}\n")

def pir_callback(state, mqtt_client, mqtt_topic):
    """
    Handle the motion state detected by the PIR sensor.
    Args:
        state (str): "MOTION" or "NO MOTION".
    """
    t = time.localtime()
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S', t)
    
    # Prepare the message payload
    message = {
        "timestamp": timestamp,
        "pir_state": state
    }
    result = mqtt_client.publish(mqtt_topic, json.dumps(message))
    if result.rc == mqtt.MQTT_ERR_SUCCESS:
        print("Message successfully published!")
    else:
        print(f"Failed to publish message. Error code: {result.rc}")
    # Optional: Print for debugging
    print(f"Published to MQTT: {message}")

def dpir_callback(state, mqtt_client, mqtt_topic):
    t = time.localtime()
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S', t)

    door_state = "OPEN " if state == "MOTION" else "CLOSED"

    # Prepare the message payload
    message = {
        "timestamp": timestamp,
        "pir_state": state,
        "door_state": door_state
    }
    result = mqtt_client.publish(mqtt_topic, json.dumps(message))
    if result.rc == mqtt.MQTT_ERR_SUCCESS:
        print("Message successfully published!")
    else:
        print(f"Failed to publish message. Error code: {result.rc}")
    # Optional: Print for debugging
    print(f"Published to MQTT: {message}")


def run_pir(settings, threads, stop_event,  mqtt_client, mqtt_topic, is_door=False,):
    if settings['simulated']:
        # print("\nStarting PIR simulator")
        if is_door:
            pir_thread = threading.Thread(target=run_pir_simulator, args=(2, dpir_callback, stop_event, mqtt_client, mqtt_topic))
        else:
            pir_thread = threading.Thread(target=run_pir_simulator, args=(2, pir_callback, stop_event, mqtt_client, mqtt_topic))
        pir_thread.start()
        threads.append(pir_thread)
        # print("\nPIR simulator started")
    else:
        # For actual hardware integration (if needed), you would use GPIO control here
        from simulation.sensors.pir import run_pir_loop, PIR
        # print("Starting PIR loop")
        pir = PIR(settings['pin'])
        if is_door:
            pir_thread = threading.Thread(target=run_pir_loop, args=(pir, 2, dpir_callback, stop_event, mqtt_client, mqtt_topic))
        else:
            pir_thread = threading.Thread(target=run_pir_loop, args=(pir, 2, pir_callback, stop_event, mqtt_client, mqtt_topic))
        pir_thread.start()
        threads.append(pir_thread)
        # print("PIR loop started")
