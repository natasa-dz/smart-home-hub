import threading
import time
import paho.mqtt.client as mqtt
import json
from simulators.pir import run_pir_simulator


def pir_callback(state, mqtt_topic, daemon, simulated):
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
        "pir_state": state,
        "simulated": simulated
    }

    daemon.add_data(message, mqtt_topic)


def dpir_callback(state, mqtt_topic, daemon, simulated):
    t = time.localtime()
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S', t)

    door_state = "OPEN " if state == "MOTION" else "CLOSED"

    # Prepare the message payload
    message = {
        "timestamp": timestamp,
        "pir_state": state,
        "door_state": door_state,
        "simulated": simulated
    }
    daemon.add_data(message, mqtt_topic)



def run_pir(settings, threads, stop_event, daemon, is_door=False):
    mqtt_topic = settings['topic']
    
    if settings['simulated']:
        if is_door:
            pir_thread = threading.Thread(target=run_pir_simulator, args=(2, dpir_callback, stop_event, mqtt_topic, daemon))
        else:
            pir_thread = threading.Thread(target=run_pir_simulator, args=(2, pir_callback, stop_event, mqtt_topic, daemon))
        pir_thread.start()
        threads.append(pir_thread)
    else:
        from simulation.sensors.pir import run_pir_loop, PIR
        pir = PIR(settings['pin'])
        if is_door:
            pir_thread = threading.Thread(target=run_pir_loop, args=(pir, 2, dpir_callback, stop_event, mqtt_topic, daemon))
        else:
            pir_thread = threading.Thread(target=run_pir_loop, args=(pir, 2, pir_callback, stop_event, mqtt_topic, daemon))
        pir_thread.start()
        threads.append(pir_thread)
