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

def led_callback(door_state, mqtt_client, mqtt_topic):
    t = time.localtime()
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S', t)

    led_state = "ON" if door_state == "OPEN" else "OFF"

    message = {
        "timestamp": timestamp,
        "led_state": led_state,
        "door_state": door_state
    }

     # Publish the message to the MQTT topic
    result = mqtt_client.publish(mqtt_topic, json.dumps(message))
    if result.rc == mqtt.MQTT_ERR_SUCCESS:
        print("Message successfully published!")
    else:
        print(f"Failed to publish message. Error code: {result.rc}")
    # Optional: Print for debugging
    print(f"Published to MQTT: {message}")
    


def run_led(settings, threads, stop_event, mqtt_client, mqtt_topic):
    if settings['simulated']:
        # print("\nStarting LED simulator")
        led_thread = threading.Thread(target=run_led_simulator, args=(2, led_callback, stop_event, mqtt_client, mqtt_topic))
        led_thread.start()
        threads.append(led_thread)
        # print("\nLED simulator started")
    else:
        # For actual hardware integration (if needed), you would use GPIO control here
        from simulation.sensors.led import run_led_loop, LED
        # print("Starting LED loop")
        led = LED(settings['pin'])
        led_thread = threading.Thread(target=run_led_loop, args=(led, 2, led_callback, stop_event, mqtt_client, mqtt_topic))
        led_thread.start()
        threads.append(led_thread)
        # print("LED loop started")
