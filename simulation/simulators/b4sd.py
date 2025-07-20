import time
import random
from datetime import datetime
from state.alarm_clock_state import is_alarm_active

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

def run_segment_simulation(delay, callback, stop_event, mqtt_topic, daemon, device_name, pi, show_clock=False):
    """
    Simulate a 7-segment display loop.
    - If alarm is active: blink current time (0.5s on/off).
    - If alarm is inactive: display clock or random number normally.
    """
    display_on = True

    while not stop_event.is_set():
        if is_alarm_active():
            if display_on:
                now = datetime.now()
                time_digits = f"{now.hour:02d}{now.minute:02d}"
                number = {
                    i: numbers[int(digit)]
                    for i, digit in enumerate(time_digits)
                }
                print(f"⏰ [B4SD] Display ON (clock): {time_digits}")
            else:
                number = {i: [False]*7 for i in range(4)}
                print(f"⏰ [B4SD] Budilnik - prikaz OFF")
            display_on = not display_on

        elif show_clock:
            now = datetime.now()
            time_digits = f"{now.hour:02d}{now.minute:02d}"
            number = {
                i: numbers[int(digit)]
                for i, digit in enumerate(time_digits)
            }
            print(f"🕒 Displaying time: {time_digits}")

        else:
            rand = random.randint(0, 9999)
            number_str = str(rand).zfill(4)
            number = {
                i: numbers[int(digit)]
                for i, digit in enumerate(number_str)
            }
            print(f"🔢 Displaying random number: {number_str}")

        callback(number, mqtt_topic, daemon, True, device_name, pi)
        time.sleep(0.5 if is_alarm_active() else delay)
