import random
import time

def run_keypad_simulator(delay, callback, stop_event, mqtt_topic, daemon, device_name, pi):
    """
    Simulates the behavior of a keypad by randomly selecting keys.

    Args:
        delay (int): Delay in seconds between key presses.
        callback (function): Function to handle the simulated key press.
        stop_event (threading.Event): Event to stop the simulation loop.
    """
    keys = ["1", "2", "3", "A", "4", "5", "6", "B", "7", "8", "9", "C", "*", "0", "#", "D"]  # Define keypad keys

    while not stop_event.is_set():
        # Randomly pick a key from the keypad
        key = random.choice(keys)

        # Invoke the callback with the selected key
        callback(key, mqtt_topic, daemon, True, device_name, pi)

        # Wait for the specified delay before the next key press
        time.sleep(delay)
