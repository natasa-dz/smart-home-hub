import random
import time

def run_button_simulator(delay, callback, stop_event, mqtt_topic, daemon, device_name, pi, alarm_handler = None):
    """
    Simulates the door sensor (button) behavior by cycling through OPEN and CLOSED states.

    Args:
        delay (int): Delay in seconds between toggling states.
        callback (function): Function to handle button state changes.
        stop_event (threading.Event): Event to stop the simulation loop.
    """
    states = {
        "PRESSED": "OPEN",  # Map button states to door states
        "RELEASED": "CLOSED"
    }
    while not stop_event.is_set():
        # Randomly pick a state for simulation
        button_state = random.choice(list(states.keys()))
        
        # simulate ALARM state
        #button_state = "PRESSED" 
        door_state = states[button_state]
        # Invoke the callback to handle the simulated state
        callback(button_state,door_state, mqtt_topic, daemon, True, device_name, pi, alarm_handler)

        # Wait for the next cycle
        time.sleep(delay)

