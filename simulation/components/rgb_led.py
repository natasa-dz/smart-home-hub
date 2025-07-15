import threading
import time
import json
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


def handle_mqtt_rgb_message(msg, daemon, pi):
    try:
        payload = json.loads(msg.payload.decode())

        timestamp = time.strftime('%Y-%m-%d %H:%M:%S')
        state = led_state["on"]

        if "state" in payload:
            led_state["on"] = payload["state"].upper() == "ON"
            led_state["external_control"] = True
            print(f"💡 RGB LED turned {'ON' if led_state['on'] else 'OFF'}")

        if "color" in payload:
            led_state["color"] = payload["color"]
            led_state["external_control"] = True
            r, g, b = led_state["color"].values()
            print(f"🎨 Color set to R={r}, G={g}, B={b}")

        # Send one unified message
        message = {
            "timestamp": timestamp,
            "state": "ON" if led_state["on"] else "OFF",
            "color": led_state["color"],
            "simulated": True,
            "device": "BRGB",
            "pi": pi
        }

        daemon.add_data(message, "BRGB")

    except Exception as e:
        print(f"❌ Error handling RGB message: {e}")

def run_rgb_led(settings, threads, stop_event, daemon, mqtt_client):
    mqtt_topic = settings['topic']
    device_name = settings['name']
    pi = settings['pi']

    def on_message(client, userdata, msg):
        handle_mqtt_rgb_message(msg, daemon, pi)

    mqtt_client.subscribe("BRGB")
    mqtt_client.message_callback_add("BRGB", on_message)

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

