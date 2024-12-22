import random
import time

def run_uds_simulator(delay, callback, stop_event, mqtt_client, mqtt_topic="test_topic"):
    """
    Simulates the ultrasonic distance sensor by generating random distance values.

    Args:
        delay (int): Delay in seconds between measurements.
        callback (function): Function to handle distance data.
        stop_event (threading.Event): Event to stop the simulation.
    """
    while not stop_event.is_set():
        # Simulating random distance between 10 cm and 200 cm
        distance = random.uniform(10, 200)
        callback(distance, mqtt_client, mqtt_topic)

        time.sleep(delay)
