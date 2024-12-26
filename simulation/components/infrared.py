import threading
import time
import json
from simulators.infrared import run_ir_sensor_simulation
import paho.mqtt.client as mqtt


def infrared_callback(state, mqtt_topic, daemon, simulated, device_name, pi):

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
    
    daemon.add_data(message, mqtt_topic)



def run_infrared(settings, threads, stop_event, daemon):
 
    mqtt_topic = settings['topic']
    device_name = settings['device']
    pi = settings['pi']

    if settings['simulated']:
        infrared_thread = threading.Thread(target=run_ir_sensor_simulation, args=(2, infrared_callback, stop_event, mqtt_topic, daemon, device_name, pi))
        infrared_thread.start()
        threads.append(infrared_thread)
    else:
        from simulation.sensors.infrared import IRSensor, run_ir_sensor_loop
        sensor = IRSensor(settings['pin'])
        infrared_thread = threading.Thread(target=run_ir_sensor_loop, args=(sensor, 0.2, infrared_callback, stop_event, mqtt_topic, daemon, device_name, pi))
        infrared_thread.start()
        threads.append(infrared_thread)
