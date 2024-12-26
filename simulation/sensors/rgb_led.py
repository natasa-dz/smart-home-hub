import time
import RPi.GPIO as GPIO

class RGBLED:
    """
    A class to control an RGB LED (or LED strip) connected to a Raspberry Pi GPIO pins.
    """

    def __init__(self, red_pin, green_pin, blue_pin):
        """
        Initialize the RGBLED class with the GPIO pins for Red, Green, and Blue channels.

        Args:
            red_pin (int): The GPIO pin connected to the Red channel of the LED.
            green_pin (int): The GPIO pin connected to the Green channel of the LED.
            blue_pin (int): The GPIO pin connected to the Blue channel of the LED.
        """
        self.red_pin = red_pin
        self.green_pin = green_pin
        self.blue_pin = blue_pin

        GPIO.setmode(GPIO.BCM)  # Use BCM GPIO numbering
        GPIO.setup(self.red_pin, GPIO.OUT)
        GPIO.setup(self.green_pin, GPIO.OUT)
        GPIO.setup(self.blue_pin, GPIO.OUT)

        # Set initial state to OFF (low for each color)
        self.red_pwm = GPIO.PWM(self.red_pin, 1000)  # 1kHz frequency
        self.green_pwm = GPIO.PWM(self.green_pin, 1000)
        self.blue_pwm = GPIO.PWM(self.blue_pin, 1000)

        self.red_pwm.start(0)
        self.green_pwm.start(0)
        self.blue_pwm.start(0)

    def set_color(self, red, green, blue):
        """
        Set the RGB color by adjusting the PWM values.

        Args:
            red (int): The brightness of the Red channel (0-100).
            green (int): The brightness of the Green channel (0-100).
            blue (int): The brightness of the Blue channel (0-100).
        """
        self.red_pwm.ChangeDutyCycle(red)
        self.green_pwm.ChangeDutyCycle(green)
        self.blue_pwm.ChangeDutyCycle(blue)

    def cleanup(self):
        """Clean up the GPIO pins and reset GPIO settings."""
        self.red_pwm.stop()
        self.green_pwm.stop()
        self.blue_pwm.stop()
        GPIO.cleanup([self.red_pin, self.green_pin, self.blue_pin])

def run_rgb_led_loop(rgb_led, delay, callback, stop_event, mqtt_topic, daemon, device_name, pi):
    """
    Monitors the RGB LED and triggers the callback with the color state.

    Args:
        rgb_led (RGBLED): The RGBLED object.
        delay (float): The time delay between changing the LED color (in seconds).
        callback (function): The function to process the color change.
        stop_event (threading.Event): Event to stop the loop when set.
    """
    while True:
        # For example, cycling through different colors
        # This can be customized as per your requirement
        rgb_led.set_color(255, 0, 0)  # Red
        callback("Red", mqtt_topic, daemon, False, device_name, pi)
        time.sleep(delay)

        rgb_led.set_color(0, 255, 0)  # Green
        callback("Green", mqtt_topic, daemon, False, device_name, pi)
        time.sleep(delay)

        rgb_led.set_color(0, 0, 255)  # Blue
        callback("Blue", mqtt_topic, daemon, False, device_name, pi)
        time.sleep(delay)

        rgb_led.set_color(255, 255, 0)  # Yellow (Red + Green)
        callback("Yellow", mqtt_topic, daemon, False, device_name, pi)
        time.sleep(delay)

        rgb_led.set_color(0, 255, 255)  # Cyan (Green + Blue)
        callback("Cyan", mqtt_topic, daemon, False, device_name, pi)
        time.sleep(delay)

        rgb_led.set_color(255, 0, 255)  # Magenta (Red + Blue)
        callback("Magenta", mqtt_topic, daemon, False, device_name, pi)
        time.sleep(delay)

        rgb_led.set_color(255, 255, 255)  # White (All colors)
        callback("White", mqtt_topic, daemon, False, device_name, pi)
        time.sleep(delay)

        rgb_led.set_color(0, 0, 0)  # Off (All colors off)
        callback("Off", mqtt_topic, daemon, False, device_name, pi)
        time.sleep(delay)

        # Check if the stop event is set, and break the loop if so
        if stop_event.is_set():
            break

    rgb_led.cleanup()
