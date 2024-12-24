try:
    import RPi.GPIO as GPIO
except ImportError:
    from simulation.gpio_mock import GPIO

import time


class LED(object):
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
        GPIO.setup(self.pin, GPIO.OUT)  # Set pin as output
        self.state = GPIO.LOW  # Initially set to OFF
        GPIO.output(self.pin, self.state)

    def turn_on(self):
        """Turn the LED ON."""
        self.state = GPIO.HIGH
        GPIO.output(self.pin, self.state)

    def turn_off(self):
        """Turn the LED OFF."""
        self.state = GPIO.LOW
        GPIO.output(self.pin, self.state)

    def toggle(self):
        """Toggle the LED state."""
        self.state = GPIO.LOW if self.state == GPIO.HIGH else GPIO.HIGH
        GPIO.output(self.pin, self.state)

    def cleanup(self):
        """Clean up the GPIO pin (turn off LED and reset GPIO settings)."""
        self.turn_off()
        GPIO.cleanup(self.pin)

def run_led_loop(led, delay, callback, stop_event, mqtt_topic, daemon, device_name, pi):

    while not stop_event.is_set():

        led.toggle()
        state = "ON" if led.state == GPIO.HIGH else "OFF"
        callback(state, mqtt_topic, daemon, False, device_name, pi)
        time.sleep(delay)

    led.cleanup()


