import time
import random
from state.rgb_led_state import led_state

def run_rgb_led_loop_simulator(delay, callback, stop_event, mqtt_topic, daemon, device_name, pi):
    """
    Simulate the RGB LED loop with random color changes.

    Args:
        delay (float): The time delay between changing the LED color (in seconds).
        callback (function): The function to process the color change.
        stop_event (threading.Event): Event to stop the loop when set.
    """

    colors = [
        {"r": 255, "g": 0, "b": 0},
        {"r": 0, "g": 255, "b": 0},
        {"r": 0, "g": 0, "b": 255},
        {"r": 255, "g": 255, "b": 0},
        {"r": 0, "g": 255, "b": 255},
        {"r": 255, "g": 0, "b": 255},
        {"r": 255, "g": 255, "b": 255},
        {"r": 0, "g": 0, "b": 0}  # OFF
    ]

    i = 0
    while not stop_event.is_set():
        if not led_state["external_control"]:
            led_state["color"] = colors[i % len(colors)]
            led_state["on"] = any(v > 0 for v in led_state["color"].values())
            callback(led_state["color"], mqtt_topic, daemon, True, device_name, pi)
            i += 1
        time.sleep(delay)




