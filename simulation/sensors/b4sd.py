import RPi.GPIO as GPIO
import time
import random

class SevenSegmentDisplay:
    """
    A class to control a 4-digit 7-segment display.
    """

    def __init__(self, segment_pins, digit_pins):
        """
        Initialize the display with the GPIO pins.

        Args:
            segment_pins (dict): Mapping of segment names ('A', 'B', ..., 'G', 'DP') to GPIO pins.
            digit_pins (list): List of GPIO pins for digit selection.
        """
        self.segment_pins = segment_pins
        self.digit_pins = digit_pins
        self.numbers = {
            0: [True, True, True, True, True, True, False],
            1: [False, True, True, False, False, False, False],
            2: [True, True, False, True, True, False, True],
            3: [True, True, True, True, False, False, True],
            4: [False, True, True, False, False, True, True],
            5: [True, False, True, True, False, True, True],
            6: [True, False, True, True, True, True, True],
            7: [True, True, True, False, False, False, False],
            8: [True, True, True, True, True, True, True],
            9: [True, True, True, True, False, True, True],
        }
        self.setup()

    def setup(self):
        """Set up GPIO pins for the 7-segment display."""
        GPIO.setmode(GPIO.BCM)
        for pin in self.segment_pins.values():
            GPIO.setup(pin, GPIO.OUT)
            GPIO.output(pin, False)  # Initially turn off all segments
        for pin in self.digit_pins:
            GPIO.setup(pin, GPIO.OUT)
            GPIO.output(pin, False)  # Initially turn off all digits

    def read_state(self):
        """Simulate reading the current display state (not typically needed for display)."""
        return "DISPLAYING"

    def display_number(self, number):
        """Display a single digit (0-9) on the 7-segment display."""
        for i, pin in enumerate(self.segment_pins.values()):
            GPIO.output(pin, self.numbers[number][i])

    def activate_digit(self, digit):
        """Activate a specific digit."""
        for i, pin in enumerate(self.digit_pins):
            GPIO.output(pin, i == digit)

    def cleanup(self):
        """Clean up GPIO settings."""
        GPIO.cleanup()

def random_number_generator():
    while True:
        yield random.randint(0, 9999)  # Generiše broj između 0 i 9999

def run_segment_loop(display, delay, callback, stop_event, mqtt_topic, daemon, device_name, pi):
    """
    Continuously update the 7-segment display based on a number generator.

    Args:
        display (SevenSegmentDisplay): Instance of the SevenSegmentDisplay class.
        number_generator (iterable): An iterable yielding numbers to display.
        delay (float): Delay in seconds between updates.
        stop_event (threading.Event): Event to stop the loop.
    """
    try:
        number_generator = random_number_generator()
        for number in number_generator:
            if stop_event.is_set():
                break
            number_str = str(number).zfill(4)  # Ensure the number is 4 digits
            for digit_index, char in enumerate(number_str):
                display.activate_digit(digit_index)
                display.display_number(int(char))

            callback(number_str, mqtt_topic, daemon, False, device_name, pi)
            time.sleep(delay)

            #NOTE: this logic probably is not good
    finally:
        display.cleanup()
