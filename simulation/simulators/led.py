import random
import time

def run_led_simulator(delay, callback, stop_event, mqtt_topic, daemon, device_name, pi):
    """
    Simulates the LED light behavior based on the door state.

    Args:
        delay (int): Delay between each simulation step (in seconds).
        callback (function): Function to update the LED state.
        stop_event (threading.Event): Event to stop the simulation loop.
    """
    # Simulated door states (cycling between OPEN and CLOSED)
    states = ["OPEN", "CLOSED"]

    # Infinite loop simulating sensor state changes
    while not stop_event.is_set():
        # Randomly pick a state for simulation
        door_state = random.choice(states)

        # Invoke the callback to process the current state
        callback(door_state, mqtt_topic, daemon, True, device_name, pi)

        # Wait for the specified delay before the next state
        time.sleep(delay)
