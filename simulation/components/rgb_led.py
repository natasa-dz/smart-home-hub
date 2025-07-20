import threading
import time
from simulators.rgb_led import run_rgb_led_loop_simulator
from state.rgb_led_state import led_state


def rgb_led_callback(color_rgb, mqtt_topic, daemon, simulated, device_name, pi):
    """
    Unified callback that sends LED state and color.
    `color_rgb` is a dict like {"r": 255, "g": 0, "b": 0}
    """
    state = "OFF" if all(v == 0 for v in color_rgb.values()) else "ON"

    t = time.localtime()
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S', t)

    message = {
        "timestamp": timestamp,
        "state": state,
        "color": color_rgb,
        "simulated": simulated,
        "device": device_name,
        "pi": pi
    }

    daemon.add_data(message, mqtt_topic)


def apply_rgb_control(color_dict, state_str, daemon, pi):
    led_state["external_control"] = True
    led_state["on"] = state_str.upper() == "ON"
    led_state["color"] = color_dict if led_state["on"] else {"r": 0, "g": 0, "b": 0}

    timestamp = time.strftime('%Y-%m-%d %H:%M:%S')
    message = {
        "timestamp": timestamp,
        "state": "ON" if led_state["on"] else "OFF",
        "color": led_state["color"],
        "simulated": True,
        "device": "BRGB",
        "pi": pi
    }
    daemon.add_data(message, "BRGB")


def reset_rgb_control():
    led_state["external_control"] = False

def run_rgb_led(settings, threads, stop_event, daemon, mqtt_client):
    mqtt_topic = settings['topic']
    device_name = settings['name']
    pi = settings['pi']

    if settings['simulated']:
        rgb_led_thread = threading.Thread(
            target=run_rgb_led_loop_simulator,
            args=(2, rgb_led_callback, stop_event, mqtt_topic, daemon, device_name, pi)
        )
        rgb_led_thread.start()
        threads.append(rgb_led_thread)
    else:
        from simulation.sensors.rgb_led import RGBLED, run_rgb_led_loop
        sensor = RGBLED(settings['pin'])
        rgb_led_thread = threading.Thread(
            target=run_rgb_led_loop,
            args=(sensor, 0.2, rgb_led_callback, stop_event, mqtt_topic, daemon, device_name, pi)
        )
        rgb_led_thread.start()
        threads.append(rgb_led_thread)

