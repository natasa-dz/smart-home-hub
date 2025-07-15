import random
import time
from state.led_state import get_led_mode, is_led_triggered

def run_led_simulator(delay, callback, stop_event, mqtt_topic, daemon, device_name, pi):
    """
    Simulates the LED light behavior with auto/manual modes and 10s duration when triggered manually.
    """
    states = ["ON", "OFF"]
    last_state = None

    while not stop_event.is_set():
        mode = get_led_mode()
        if mode == "manual":
            led_state_value = "ON" if is_led_triggered() else "OFF"
        else:
            led_state_value = random.choice(states)

        if led_state_value != last_state:
            callback(led_state_value, mqtt_topic, daemon, True, device_name, pi)
            last_state = led_state_value

        time.sleep(delay)

