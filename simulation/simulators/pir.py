import random
import time

def run_pir_simulator(delay, callback, stop_event, mqtt_topic, daemon, device_name, pi):
    """
    Simulates the door buzzer behavior by cycling through ON and OFF states.

    Args:
        delay (int): Delay in seconds between toggling states.
        callback (function): Function to handle buzzer state changes.
        stop_event (threading.Event): Event to stop the simulation loop.
    """
    states = ["MOTION", "NO MOTION"]

    while not stop_event.is_set():
        # Randomly pick a state for simulation
        state = random.choice(states)

        # Invoke the callback to handle the simulated state
        callback(state, mqtt_topic, daemon, True, device_name, pi)

        # Wait for the next cycle
        time.sleep(delay)
