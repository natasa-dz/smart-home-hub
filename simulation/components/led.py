import threading
import time
import paho.mqtt.client as mqtt
import json
from simulators.led import run_led_simulator


def led_callback(door_state, mqtt_topic, daemon, simulated, device_name, pi):
    t = time.localtime()
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S', t)

    led_state = "ON" if door_state == "OPEN" else "OFF"

    message = {
        "timestamp": timestamp,
        "led_state": led_state,
        "door_state": door_state,
        "simulated": simulated,
        "device": device_name,
        "pi": pi
    }

    daemon.add_data(message, mqtt_topic)



def run_led(settings, threads, stop_event, daemon):
    mqtt_topic = settings['topic']
    device_name = settings['device']
    pi = settings['pi']

    if settings['simulated']:
        led_thread = threading.Thread(target=run_led_simulator, args=(2, led_callback, stop_event, mqtt_topic, daemon, device_name, pi))
        led_thread.start()
        threads.append(led_thread)
    else:
        from simulation.sensors.led import run_led_loop, LED
        led = LED(settings['pin'])
        led_thread = threading.Thread(target=run_led_loop, args=(led, 2, led_callback, stop_event, mqtt_topic, daemon, device_name, pi))
        led_thread.start()
        threads.append(led_thread)
