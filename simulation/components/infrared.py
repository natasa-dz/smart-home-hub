import threading
import time
import json
from simulators.infrared import run_ir_sensor_simulation
import paho.mqtt.client as mqtt
from state.rgb_led_state import led_state


def infrared_callback(state, mqtt_topic, daemon, simulated, device_name, pi, mqtt_client = None):

    t = time.localtime()
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S', t)
    
    # Prepare the message payload
    message = {
        "timestamp": timestamp,
        "state": state,
        "simulated": simulated,
        "device": device_name,
        "pi": pi
    }

    if mqtt_client:
        set_led_via_infrared(state,pi, mqtt_client, daemon)

    daemon.add_data(message, mqtt_topic)

def set_led_via_infrared(state, pi, mqtt_client, daemon):

    timestamp = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime())

    if state == "DETECTED":
        led_state["on"] = True
        led_state["color"] = {"r": 0, "g": 255, "b": 0}
    else:
        led_state["on"] = False
        led_state["color"] = {"r": 0, "g": 0, "b": 0}

    led_state["external_control"] = True

    rgb_message = {
        "timestamp": timestamp,
        "state": "ON" if led_state["on"] else "OFF",
        "color": led_state["color"],
        "simulated": True,
        "device": "BRGB",
        "pi": pi
    }
    daemon.add_data(rgb_message, "BRGB")

    mqtt_client.publish("BRGB", json.dumps(rgb_message))


def run_infrared(settings, threads, stop_event, daemon, mqtt_client = None):
 
    mqtt_topic = settings['topic']
    device_name = settings['name']
    pi = settings['pi']

    if settings['simulated']:
        infrared_thread = threading.Thread(target=run_ir_sensor_simulation, args=(2, infrared_callback, stop_event, mqtt_topic, daemon, device_name, pi, mqtt_client))
        infrared_thread.start()
        threads.append(infrared_thread)
    else:
        from simulation.sensors.infrared import IRSensor, run_ir_sensor_loop
        sensor = IRSensor(settings['pin'])
        infrared_thread = threading.Thread(target=run_ir_sensor_loop, args=(sensor, 0.2, infrared_callback, stop_event, mqtt_topic, daemon, device_name, pi))
        infrared_thread.start()
        threads.append(infrared_thread)
