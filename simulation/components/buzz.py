import threading
import time
import paho.mqtt.client as mqtt
import json
from simulators.buzz import run_buzzer_simulator


def buzz_callback(state, mqtt_topic, daemon, simulated):
    """Callback to process the buzzer state."""
    t = time.localtime()
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S', t)
    
    # Prepare the message payload
    message = {
        "timestamp": timestamp,
        "buzz_state": state,
        "simulated": simulated
    }

    daemon.add_data(message, mqtt_topic)



def run_buzzer(settings, threads, stop_event, daemon):
        mqtt_topic = settings['topic']

        if settings['simulated']:
            dht1_thread = threading.Thread(target = run_buzzer_simulator, args=(2, buzz_callback, stop_event, mqtt_topic, daemon))
            dht1_thread.start()
            threads.append(dht1_thread)
        else:
            from simulation.sensors.buzz import run_buzzer_loop, Buzzer
            buzzer = Buzzer(settings['pin'])
            buzzer_thread = threading.Thread(target=run_buzzer_loop, args=(buzzer, 2, buzz_callback, stop_event, mqtt_topic, daemon))
            buzzer_thread.start()
            threads.append(buzzer_thread)