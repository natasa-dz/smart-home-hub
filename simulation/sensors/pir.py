try:
    import RPi.GPIO as GPIO
except ImportError:
    from simulation.gpio_mock import GPIO

import time


class PIR(object):
    """
    A class to control an LED connected to a Raspberry Pi GPIO pin.
    """

    def __init__(self, pin):
        """
        Initialize the LED class with the GPIO pin.

        Args:
            pin (int): The GPIO pin connected to the LED.
        """
        self.pin = pin
        GPIO.setmode(GPIO.BCM)  # Use BCM GPIO numbering
        GPIO.setup(self.pin, GPIO.IN)  # Set pin as output
        self.state = "NO MOTION"  # Initially set to OFF

    def read_state(self):
        """
        Read the current state of the PIR sensor.

        Returns:
            str: "MOTION" if motion is detected, otherwise "NO MOTION".
        """
        self.state = "MOTION" if GPIO.input(self.pin) == GPIO.HIGH else "NO MOTION"
        return self.state

    def cleanup(self):
        """Clean up the GPIO pin and reset GPIO settings."""
        GPIO.cleanup(self.pin)


def run_pir_loop(pir_sensor, delay, callback, stop_event, mqtt_topic, daemon, device_name, pi):
    """
    Continuously monitor the PIR sensor and execute a callback with its state.

    Args:
        pir_sensor (PIRSensor): The PIR sensor instance.
        delay (int): Delay in seconds between state checks.
        callback (function): A function to handle the PIR sensor state changes.
        stop_event (threading.Event): Event to stop the loop.
    """
    try:
        while not stop_event.is_set():
            # Read the PIR sensor state
            state = pir_sensor.read_state()

            # Execute the callback with the current state
            callback(state, mqtt_topic, daemon, False, device_name, pi)

            # Wait for the next cycle
            time.sleep(delay)
    finally:
        pir_sensor.cleanup()