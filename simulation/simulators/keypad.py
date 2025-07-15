import random
import time

def run_keypad_simulator(delay, callback, stop_event, mqtt_topic, daemon, device_name, pi, alarm_manager=None, mode = "random"):
    """
    Simulates the behavior of a keypad by randomly selecting keys or simulating PIN entry.

    Args:
        delay (int): Delay between key presses.
        mode (str): 'random' or 'pin'
    """

    keys = ["1", "2", "3", "A", "4", "5", "6", "B", "7", "8", "9", "C", "*", "0", "#", "D"]
    pin_sequences = [["1", "2", "3", "4"], ["4", "3", "2", "1"]]  # can simulate more than one PIN
    current_sequence = []

    while not stop_event.is_set():
        if mode == "pin":
            if not current_sequence:
                current_sequence = random.choice(pin_sequences).copy()

            key = current_sequence.pop(0)

        else:
            key = random.choice(keys)

        callback(key, mqtt_topic, daemon, True, device_name, pi, alarm_manager, mode)

        time.sleep(delay)
