try:
    import RPi.GPIO as GPIO
except ImportError:
    from simulation.gpio_mock import GPIO
import time

class DoorSensor:
    """
    A class to monitor a door sensor (push button) connected to a Raspberry Pi GPIO pin.
    """

    def __init__(self, pin):
        """
        Initialize the door sensor class with the GPIO pin.

        Args:
            pin (int): The GPIO pin connected to the door sensor (button).
        """
        self.pin = pin
        GPIO.setmode(GPIO.BCM)  # Use BCM GPIO numbering
        GPIO.setup(self.pin, GPIO.IN, pull_up_down=GPIO.PUD_UP)  # Set pin as input with pull-up resistor
        self.state = "OPEN"  # Initial state
        self.button_state = "RELEASED"  # Initial button state

    def read_state(self):
        """
        Read the current state of the door sensor.

        Returns:
            str: "CLOSED" if the button is pressed, otherwise "OPEN".
        """
        if GPIO.input(self.pin) == GPIO.LOW:
            self.button_state = "PRESSED"
            # Button pressed
            self.state = "CLOSED"
        else:  # Button released
            self.button_state = "RELEASED"

            self.state = "OPEN"
        return self.button_state,self.state

    def cleanup(self):
        """Clean up the GPIO pin and reset GPIO settings."""
        GPIO.cleanup(self.pin)

def run_button_loop(sensor, delay, callback, stop_event, mqtt_topic, daemon, device_name, pi):

    """
    Monitors a door sensor and triggers a callback based on its state.

    Args:
        sensor (DoorSensor): Instance of the DoorSensor class.
        delay (float): Delay in seconds between state checks.
        callback (function): Function to process the door state.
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
        # Perform cleanup when stopping
        sensor.cleanup()
