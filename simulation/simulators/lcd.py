import time
import threading

def run_lcd_simulation(delay, callback, stop_event, mqtt_topic, daemon, device_name, pi, env_handler = None):
    """
    Simulate an LCD display updating its state.

    Args:
        delay (float): Delay in seconds between each state update.
        callback (function): A function to process the current simulated state.
        stop_event (threading.Event): Event to stop the simulation loop.
    """
    states = ["DISPLAY_ON", "DISPLAY_OFF"]  # Possible states for the LCD
    while not stop_event.is_set():
        for state in states:
            if stop_event.is_set():
                break

            # Simulate the current state
            callback(state, mqtt_topic, daemon, True, device_name, pi, env_handler)
            # Wait before switching to the next state
            time.sleep(delay)


