import time
import random


def run_rgb_led_loop_simulator(delay, callback, stop_event, mqtt_topic, daemon, device_name, pi):
    """
    Simulate the RGB LED loop with random color changes.

    Args:
        delay (float): The time delay between changing the LED color (in seconds).
        callback (function): The function to process the color change.
        stop_event (threading.Event): Event to stop the loop when set.
    """
    while not stop_event.is_set():
        callback("Red", mqtt_topic, daemon, True, device_name, pi)
        time.sleep(delay)

        callback("Green", mqtt_topic, daemon, True, device_name, pi)
        time.sleep(delay)

        callback("Blue", mqtt_topic, daemon, True, device_name, pi)
        time.sleep(delay)

        callback("Yellow", mqtt_topic, daemon, True, device_name, pi)
        time.sleep(delay)

        callback("Cyan", mqtt_topic, daemon, True, device_name, pi)
        time.sleep(delay)

        callback("Magenta", mqtt_topic, daemon, True, device_name, pi)
        time.sleep(delay)

        callback("White", mqtt_topic, daemon, True, device_name, pi)
        time.sleep(delay)

        callback("Off", mqtt_topic, daemon, True, device_name, pi)
        time.sleep(delay)



