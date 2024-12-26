import threading
import time
import json
from simulators.rgb_led import run_rgb_led_loop_simulator
import paho.mqtt.client as mqtt


def rgb_led_callback(color_name, mqtt_topic, daemon, simulated, device_name, pi):

    t = time.localtime()
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S', t)
    
    # Prepare the message payload
    message = {
        "timestamp": timestamp,
        "color_name": color_name,
        "simulated": simulated,
        "device": device_name,
        "pi": pi
    }
    
    daemon.add_data(message, mqtt_topic)



def run_rgb_led(settings, threads, stop_event, daemon):
  
    mqtt_topic = settings['topic']
    device_name = settings['device']
    pi = settings['pi']

    if settings['simulated']:
        rgb_led_thread = threading.Thread(target=run_rgb_led_loop_simulator, args=(2, rgb_led_callback, stop_event, mqtt_topic, daemon, device_name, pi))
        rgb_led_thread.start()
        threads.append(rgb_led_thread)
    else:
        from simulation.sensors.rgb_led import RGBLED, run_rgb_led_loop
        sensor = RGBLED(settings['pin'])
        #NOTE: pins not set right
        rgb_led_thread = threading.Thread(target=run_rgb_led_loop, args=(sensor, 0.2, rgb_led_callback, stop_event, mqtt_topic, daemon, device_name, pi))
        rgb_led_thread.start()
        threads.append(rgb_led_thread)
