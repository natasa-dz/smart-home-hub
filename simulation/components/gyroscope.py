import threading
import time
import json
from simulators.gyroscope import run_gyroscope_simulation
import paho.mqtt.client as mqtt


def gyroscope_callback(gyro_data, accel_data, mqtt_topic, daemon, simulated, device_name, pi, alarm_manager = None):

    t = time.localtime()
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S', t)
    
    # Prepare the message payload
    message = {
        "timestamp": timestamp,
        "gyro_data": gyro_data,
        "accel_data": accel_data,
        "simulated": simulated,
        "device": device_name,
        "pi": pi
    }

    gyro_threshold = 150.0
    accel_threshold = 1.5

    try:
        if alarm_manager:
            if (
                any(abs(float(v)) > gyro_threshold for v in gyro_data.values()) or
                any(abs(float(v)) > accel_threshold for v in accel_data.values())
            ):
                print(f"⚠️ GSG ({device_name}) significant movement detected — triggering ALARM.")
                alarm_manager.handle_gyro_alert(device_name)

    except Exception as e:
        print(f"❌ Error evaluating gyro/accel values: {e}")
    
    daemon.add_data(message, mqtt_topic)



def run_gyroscope(settings, threads, stop_event, daemon, alarm_manager = None):
    
    mqtt_topic = settings['topic']
    device_name = settings['name']
    pi = settings['pi']

    if settings['simulated']:
        gyroscope_thread = threading.Thread(target=run_gyroscope_simulation, args=(2, gyroscope_callback, stop_event, mqtt_topic, daemon, device_name, pi, alarm_manager))
        gyroscope_thread.start()
        threads.append(gyroscope_thread)
    else:
        from simulation.sensors.gyroscope import Gyroscope, run_gyroscope_loop
        # NOTE: address of sensor not set?
        gyroscope = Gyroscope()
        gyroscope_thread = threading.Thread(target=run_gyroscope_loop, args=(gyroscope, 0.2, gyroscope_callback, stop_event, mqtt_topic, daemon, device_name, pi))
        gyroscope_thread.start()
        threads.append(gyroscope_thread)
        
