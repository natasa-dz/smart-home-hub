import threading
import time
import paho.mqtt.client as mqtt
import json
from simulators.pir import run_pir_simulator


def pir_callback(state, mqtt_topic, daemon, simulated, device_name, pi, motion_handler = None, alarm_manager = None):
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
        "simulated": simulated,
        "device": device_name,
        "pi": pi
    }
    
    if alarm_manager and state == "MOTION":
        alarm_manager.handle_empty_motion(device_name)    

    daemon.add_data(message, mqtt_topic)


def dpir_callback(state, mqtt_topic, daemon, simulated, device_name, pi, motion_handler=None, alarm_manager = None):

    t = time.localtime()
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S', t)


    door_state = "OPEN" if state == "MOTION" else "CLOSED"

    # Prepare the message payload
    message = {
        "timestamp": timestamp,
        "pir_state": state,
        "door_state": door_state,
        "simulated": simulated,
        "device": device_name,
        "pi": pi
    }

    if state == "MOTION" and motion_handler:
        motion_handler.handle_motion(device_name, message)

    daemon.add_data(message, mqtt_topic)



def run_pir(settings, threads, stop_event, daemon, is_door=False, motion_handler =None, alarm_manager = None):
    mqtt_topic = settings['topic']
    device_name = settings['name']
    pi = settings['pi']
    
    if settings['simulated']:
        pir_thread = threading.Thread(
            target=run_pir_simulator,
            kwargs={
                "delay": 2,
                "callback": dpir_callback if is_door else pir_callback,
                "stop_event": stop_event,
                "mqtt_topic": mqtt_topic,
                "daemon": daemon,
                "device_name": device_name,
                "pi": pi,
                "motion_handler": motion_handler,
                "alarm_manager": alarm_manager
            }
        )
        pir_thread.start()
        threads.append(pir_thread)

    else:
        from simulation.sensors.pir import run_pir_loop, PIR
        pir = PIR(settings['pin'])
        if is_door:
            pir_thread = threading.Thread(target=run_pir_loop, args=(pir, 2, dpir_callback, stop_event, mqtt_topic, daemon, device_name, pi))
        else:
            pir_thread = threading.Thread(target=run_pir_loop, args=(pir, 2, pir_callback, stop_event, mqtt_topic, daemon, device_name, pi))
        pir_thread.start()
        threads.append(pir_thread)
