import time
import threading 
from simulators.b4sd import run_segment_simulation
import json

def segment_callback(number, mqtt_topic, daemon, simulated, device_name, pi):

    t = time.localtime()
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S', t)
    
    # Prepare the message payload
    message = {
        "timestamp": timestamp,
        "number": json.dumps(number),
        "simulated": simulated,
        "device": device_name,
        "pi": pi
    }

    daemon.add_data(message, mqtt_topic)



def run_segments(settings, threads, stop_event, daemon):
    mqtt_topic = settings['topic']
    device_name = settings['name']
    pi = settings['pi']
    show_clock = settings.get("show_clock", False)
    if settings['simulated']:
        bs4d_thread = threading.Thread(target=run_segment_simulation, args=(2, segment_callback, stop_event, mqtt_topic, daemon, device_name, pi, show_clock))
        bs4d_thread.start()
        threads.append(bs4d_thread)
    else:
        from simulation.sensors.b4sd import SevenSegmentDisplay, run_segment_loop
        display = SevenSegmentDisplay(settings['pin'])
        bs4d_thread = threading.Thread(target=run_segment_loop, args=(display, 0.2, segment_callback, stop_event, mqtt_topic, daemon, device_name, pi))
        bs4d_thread.start()
        threads.append(bs4d_thread)

