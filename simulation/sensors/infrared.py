import RPi.GPIO as GPIO
import time

class IRSensor:
    """
    A class to monitor an IR sensor connected to a Raspberry Pi GPIO pin.
    """

    def __init__(self, pin):
        """
        Initialize the IR sensor with the GPIO pin.

        Args:
            pin (int): GPIO pin connected to the IR sensor.
        """
        self.pin = pin
        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.pin, GPIO.IN)

    def read_state(self):
        """
        Read the current state of the IR sensor.

        Returns:
            str: "DETECTED" if the sensor detects an object, otherwise "CLEAR".
        """
        if GPIO.input(self.pin) == GPIO.LOW:  # Adjust for sensor logic
            return "DETECTED"
        else:
            return "CLEAR"

    def cleanup(self):
        """Clean up the GPIO pin and reset GPIO settings."""
        GPIO.cleanup(self.pin)


def run_ir_sensor_loop(sensor, delay, callback, stop_event, mqtt_topic, daemon, device_name, pi):
    """
    Monitors the IR sensor and triggers a callback based on its state.

    Args:
        sensor (IRSensor): Instance of the IRSensor class.
        delay (float): Delay in seconds between state checks.
        callback (function): Function to process the IR sensor state.
        stop_event (threading.Event): Event to stop the loop.
    """
    try:
        while not stop_event.is_set():
            # Read the current state of the sensor
            state = sensor.read_state()

            # Invoke the callback with the current state
            callback(state, mqtt_topic, daemon, False, device_name, pi)

            # Wait for the specified delay before the next check
            time.sleep(delay)
    finally:
        sensor.cleanup()
