import random
import time

def run_uds_simulator(delay, callback, stop_event, mqtt_topic, daemon, device_name, pi, motion_handler = None):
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
        callback(distance, mqtt_topic, daemon, True, device_name, pi, motion_handler)

        if motion_handler:
            motion_handler.handle_distance(device_name, distance)

        time.sleep(delay)
