import time
import random
import threading

def run_gyroscope_simulation(delay, callback, stop_event, mqtt_topic, daemon, device_name, pi, alarm_manager = None):
    """
    Simulate gyroscope and accelerometer readings in a loop.

    Args:
        delay (float): Time delay between readings (in seconds).
        callback (function): Function to process the simulated data.
        stop_event (threading.Event): Event to stop the simulation loop.
    """
    
    while not stop_event.is_set():
        # Simulate gyroscope data
        gyro_data = {
            'x': random.uniform(-250.0, 250.0),
            'y': random.uniform(-250.0, 250.0),
            'z': random.uniform(-250.0, 250.0)
        }

        # Simulate accelerometer data
        accel_data = {
            'x': random.uniform(-16.0, 16.0),
            'y': random.uniform(-16.0, 16.0),
            'z': random.uniform(-16.0, 16.0)
        }

        # Trigger the callback with the simulated data
        callback(gyro_data, accel_data, mqtt_topic, daemon, True, device_name, pi, alarm_manager)

        # Wait before the next simulated reading
        time.sleep(delay)
  
