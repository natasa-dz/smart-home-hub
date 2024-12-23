import threading
import time
import paho.mqtt.client as mqtt
import json
from simulators.led import run_led_simulator

# def led_callback(door_state):
#     t = time.localtime()
#     led_state = "ON" if door_state == "OPEN" else "OFF"
#     print("=" * 20+" LED SIMULATION "+"=" * 20)
#     print(f"Timestamp: {time.strftime('%H:%M:%S', t)}")
#     print(f"Door state: {door_state}")
#     print(f"LED state: {led_state}\n")

def led_callback(door_state, mqtt_topic, daemon):
    t = time.localtime()
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S', t)

    led_state = "ON" if door_state == "OPEN" else "OFF"

    message = {
        "timestamp": timestamp,
        "led_state": led_state,
        "door_state": door_state
    }

    daemon.add_data(message, mqtt_topic)



def run_led(settings, threads, stop_event, daemon):
    mqtt_topic = settings['topic']
    
    if settings['simulated']:
        # print("\nStarting LED simulator")
        led_thread = threading.Thread(target=run_led_simulator, args=(2, led_callback, stop_event, mqtt_topic, daemon))
        led_thread.start()
        threads.append(led_thread)
        # print("\nLED simulator started")
    else:
        # For actual hardware integration (if needed), you would use GPIO control here
        from simulation.sensors.led import run_led_loop, LED
        # print("Starting LED loop")
        led = LED(settings['pin'])
        led_thread = threading.Thread(target=run_led_loop, args=(led, 2, led_callback, stop_event, mqtt_topic, daemon))
        led_thread.start()
        threads.append(led_thread)
        # print("LED loop started")
