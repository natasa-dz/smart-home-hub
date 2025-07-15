import time
import threading
import random

def run_ir_sensor_simulation(delay, callback, stop_event, mqtt_topic, daemon, device_name, pi, mqtt_client = None):
    """
    Simulate an IR sensor detecting or clearing an object.

    Args:
        delay (float): Delay in seconds between state checks.
        callback (function): Function to process the simulated IR sensor state.
        stop_event (threading.Event): Event to stop the simulation loop.
    """
    states = ["DETECTED", "CLEAR"]  # Possible states for the IR sensor
    while not stop_event.is_set():
        # Simulate a random state
        state = random.choice(states)

        # Trigger the callback with the simulated state
        callback(state, mqtt_topic, daemon, True, device_name, pi, mqtt_client)
        # Wait for the specified delay before the next state change
        time.sleep(delay)
