import random
import time
from state.buzzer_state import is_alarm_active, get_buzzer_mode
from state.alarm_clock_state import is_alarm_active as is_clock_active
def run_buzzer_simulator(delay, callback, stop_event, mqtt_topic, daemon, device_name, pi):
    """
    Simulates the door buzzer behavior by cycling through ON and OFF states.

    Args:
        delay (int): Delay in seconds between toggling states.
        callback (function): Function to handle buzzer state changes.
        stop_event (threading.Event): Event to stop the simulation loop.
    """
    last_state = None
    while not stop_event.is_set():
        mode = get_buzzer_mode()
        clock_active = is_clock_active()
        active = is_alarm_active()

        if mode == "random":
            state = random.choice(["ON", "OFF"])
        elif mode == "manual":
            state = "ON" if active else "OFF"
            if clock_active:
                state = "ON" if clock_active else "OFF"
        else:
            state = "OFF"

        if state != last_state:
            callback(state, mqtt_topic, daemon, True, device_name, pi)
            last_state = state
        
        time.sleep(delay)

