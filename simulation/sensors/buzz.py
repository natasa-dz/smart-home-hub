try:
    import RPi.GPIO as GPIO
except ImportError:
    from simulation.gpio_mock import GPIO

import time


class Buzzer:
    """
    A class to control a door buzzer connected to a Raspberry Pi GPIO pin.
    """

    def __init__(self, pin):
        """
        Initialize the Buzzer with the specified GPIO pin.

        Args:
            pin (int): The GPIO pin connected to the buzzer.
        """
        self.pin = pin
        GPIO.setmode(GPIO.BCM)  # Use BCM GPIO numbering
        GPIO.setup(self.pin, GPIO.OUT)  # Set pin as output
        self.state = GPIO.LOW  # Initially OFF
        GPIO.output(self.pin, self.state)

    def turn_on(self):
        """Turn the buzzer ON."""
        self.state = GPIO.HIGH
        GPIO.output(self.pin, self.state)

    def turn_off(self):
        """Turn the buzzer OFF."""
        self.state = GPIO.LOW
        GPIO.output(self.pin, self.state)

    def toggle(self):
        """Toggle the buzzer state."""
        self.state = GPIO.LOW if self.state == GPIO.HIGH else GPIO.HIGH
        GPIO.output(self.pin, self.state)

    def cleanup(self):
        """Clean up the GPIO pin (turn off buzzer and reset GPIO settings)."""
        self.turn_off()
        GPIO.cleanup(self.pin)

def run_buzzer_loop(buzzer, delay, callback, stop_event, mqtt_topic, daemon, device_name, pi):
    """
    Continuously control the buzzer, toggling it and invoking a callback.

    Args:
        buzzer (Buzzer): Instance of the Buzzer class.
        delay (int): Delay in seconds between toggles.
        callback (function): Function to process the buzzer state.
        stop_event (threading.Event): Event to stop the loop.
    """
    try:
        while not stop_event.is_set():
            # Toggle the buzzer state
            buzzer.toggle()

            # Determine the current state for the callback
            state = "ON" if buzzer.state == GPIO.HIGH else "OFF"

            # Invoke the callback with the current state
            callback(state, mqtt_topic, daemon, False, device_name, pi)

            # Wait before toggling again
            time.sleep(delay)
    finally:
        # Cleanup GPIO resources when the loop exits
        buzzer.cleanup()
