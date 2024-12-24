try:
    import RPi.GPIO as GPIO
except ImportError:
    from simulation.gpio_mock import GPIO
import time


class Keypad:
    """
    A class to monitor a keypad (membrane switch) with multiple buttons connected to Raspberry Pi GPIO pins.
    """

    def __init__(self, row_pins, col_pins, characters):
        """
        Initialize the keypad class with the GPIO pins for each key.

        Args:
            row_pins (list): List of GPIO pins connected to each row of the keypad.
            col_pins (list): List of GPIO pins connected to each column of the keypad.
            characters (list): The character mapping for each button (in row-major order).
        """
        self.row_pins = row_pins
        self.col_pins = col_pins
        self.characters = characters
        GPIO.setmode(GPIO.BCM)  # Use BCM GPIO numbering

        # Set up the GPIO pins for rows as outputs
        for pin in self.row_pins:
            GPIO.setup(pin, GPIO.OUT)
            GPIO.output(pin, GPIO.LOW)

        # Set up the GPIO pins for columns as inputs with pull-down resistors
        for pin in self.col_pins:
            GPIO.setup(pin, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

    def read_line(self, line_pin, characters):
        """
        Reads the state of a single row and checks each column for button presses.

        Args:
            line_pin (int): GPIO pin for the row to be checked.
            characters (list): The characters corresponding to the columns of the keypad.
        """
        GPIO.output(line_pin, GPIO.HIGH)  # Send pulse to the row

        # Check each column for a key press
        for i, col_pin in enumerate(self.col_pins):
            if GPIO.input(col_pin) == GPIO.HIGH:
                print(f"Key pressed: {characters[i]}")

        GPIO.output(line_pin, GPIO.LOW)  # Reset the row

    def read_keys(self):
        """
        Reads the entire keypad state by checking all rows and columns.
        Invokes the callback when a key is pressed.
        """
        for r_pin, chars in zip(self.row_pins, self.characters):
            self.read_line(r_pin, chars)

    def cleanup(self):
        """Clean up the GPIO pins and reset GPIO settings."""
        GPIO.cleanup(self.row_pins + self.col_pins)


def run_keypad_loop(keypad, delay, callback, stop_event, mqtt_topic, daemon, device_name, pi):
    """
    Monitors the keypad and triggers the callback with the pressed key state.

    Args:
        keypad (Keypad): The Keypad object.
        delay (float): The time delay between checking the keypad (in seconds).
        callback (function): The function to process key presses.
        stop_event (threading.Event): Event to stop the loop when set.
    """
    while True:
        # Read the keypad and check for pressed keys
        key = keypad.read_keys()

        if key:  # If a key is pressed
            callback(key, mqtt_topic, daemon, False, device_name, pi)  # Call the callback with the pressed key

        # Check if the stop event is set, and break the loop if so
        if stop_event.is_set():
            break

        # Wait for the specified delay before the next reading
        time.sleep(delay)  # Delay between checks
