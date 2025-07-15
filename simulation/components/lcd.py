import threading
import time
import json
from simulators.lcd import run_lcd_simulation
import paho.mqtt.client as mqtt


def lcd_callback(state, mqtt_topic, daemon, simulated, device_name, pi, env_handler = None):
    """
    Callback to process the button (door sensor) state and send it via MQTT.

    Args:
        button_state (str): Current button state ("PRESSED"/"RELEASED").
        door_state (str): Current door state ("OPEN"/"CLOSED").
        mqtt_topic (str): MQTT topic to publish messages.
    """
    t = time.localtime()
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S', t)
    
    message = {
        "timestamp": timestamp,
        "state": state,
        "simulated": simulated,
        "device": device_name,
        "pi": pi
    }

    message = env_handler.handle_lcd(message)
    daemon.add_data(message, mqtt_topic)



def run_lcd(settings, threads, stop_event, daemon, env_handler = None):
    mqtt_topic = settings['topic']
    device_name = settings['name']
    pi = settings['pi']
    if settings['simulated']:
        lcd_thread = threading.Thread(target=run_lcd_simulation, args=(2, lcd_callback, stop_event, mqtt_topic, daemon, device_name, pi, env_handler))
        lcd_thread.start()
        threads.append(lcd_thread)
    else:
        from simulation.sensors.lcd import Adafruit_CharLCD, run_loop
        sensor = Adafruit_CharLCD(settings['pin'])
        #NOTE: pins of sensor not set?
        lcd_thread = threading.Thread(target=run_loop, args=(sensor, 0.2, lcd_callback, stop_event, mqtt_topic, daemon, device_name, pi))
        lcd_thread.start()
        threads.append(lcd_thread)
