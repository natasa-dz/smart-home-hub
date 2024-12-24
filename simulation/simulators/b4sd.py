import time
import random

numbers = {
    0: [True, True, True, True, True, True, False],
    1: [False, True, True, False, False, False, False],
    2: [True, True, False, True, True, False, True],
    3: [True, True, True, True, False, False, True],
    4: [False, True, True, False, False, True, True],
    5: [True, False, True, True, False, True, True],
    6: [True, False, True, True, True, True, True],
    7: [True, True, True, False, False, False, False],
    8: [True, True, True, True, True, True, True],
    9: [True, True, True, True, False, True, True],
}

def run_segment_simulation(delay, callback, stop_event, mqtt_topic, daemon, device_name, pi):
    """
    Simulate a 7-segment display loop with random numbers.

    Args:
        delay (float): The time delay between displaying numbers (in seconds).
        stop_event (threading.Event): Event to stop the loop when set.
    """

    while not stop_event.is_set():
        random_number = random.randint(0, 9999)
        number_str = str(random_number).zfill(4)  # Ensure the number is 4 digits

        callback(numbers, mqtt_topic, daemon, True, device_name, pi)
        time.sleep(delay)
   