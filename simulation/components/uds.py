import threading
from simulators.uds import run_uds_simulator
import time
import json
import paho.mqtt.client as mqtt


# def uds_callback(distance):
#     t = time.localtime()
#     print("=" * 20+" UDS SIMULATION "+"=" * 20)
#     print(f"Timestamp: {time.strftime('%H:%M:%S', t)}")
#     if distance is not None:
#         print(f'Distance: {distance:.2f} cm\n')
#     else:
#         print('Measurement failed or timed out')


def uds_callback(distance, mqtt_client, mqtt_topic):
    t = time.localtime()
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S', t)
    distance = ""
    if distance is not None:
        distance = 'Distance: {distance:.2f} cm\n'
    else:
        distance = 'Measurement failed or timed out'

    
    # Prepare the message payload
    message = {
        "timestamp": timestamp,
        "distance": distance
    }

    result = mqtt_client.publish(mqtt_topic, json.dumps(message))
    if result.rc == mqtt.MQTT_ERR_SUCCESS:
        print("Message successfully published!")
    else:
        print(f"Failed to publish message. Error code: {result.rc}")
    # Optional: Print for debugging
    print(f"Published to MQTT: {message}")
    

def run_uds(settings, threads, stop_event, mqtt_client, mqtt_topic):
    if settings['simulated']:
        # print("\nStarting UDS simulator")
        uds_thread = threading.Thread(target=run_uds_simulator, args=(2, uds_callback, stop_event, mqtt_client, mqtt_topic))
        uds_thread.start()
        threads.append(uds_thread)
        # print("\nUDS simulator started")
    else:
        from simulation.sensors.uds import UltrasonicSensor, run_uds_loop
        # print("Starting UDS loop")
        uds = UltrasonicSensor(settings['trigger_pin'], settings['echo_pin'])
        uds_thread = threading.Thread(target=run_uds_loop, args=(uds, 2, uds_callback, stop_event, mqtt_client, mqtt_topic))
        uds_thread.start()
        threads.append(uds_thread)
        # print("UDS loop started")