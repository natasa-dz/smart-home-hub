
try:
    import RPi.GPIO as GPIO

except ImportError:
    from simulation.gpio_mock import GPIO

import time

class UltrasonicSensor:
    """
    A class for ultrasonic distance measurement using the HC-SR04 sensor.
    """

    def __init__(self, trig_pin, echo_pin):
        """
        Initialize the ultrasonic sensor.

        Args:
            trig_pin (int): GPIO pin for the trigger signal.
            echo_pin (int): GPIO pin for the echo signal.
        """
        self.trig_pin = trig_pin
        self.echo_pin = echo_pin
        GPIO.setmode(GPIO.BCM)  # Use BCM GPIO numbering
        GPIO.setup(self.trig_pin, GPIO.OUT)
        GPIO.setup(self.echo_pin, GPIO.IN)

    def get_distance(self):
        """
        Measure distance using the ultrasonic sensor.

        Returns:
            float: The distance in centimeters, or None if measurement fails.
        """
        GPIO.output(self.trig_pin, False)
        time.sleep(0.2)
        GPIO.output(self.trig_pin, True)
        time.sleep(0.00001)
        GPIO.output(self.trig_pin, False)

        pulse_start_time = time.time()
        pulse_end_time = time.time()

        max_iter = 100
        iter = 0
        while GPIO.input(self.echo_pin) == 0:
            if iter > max_iter:
                return None
            pulse_start_time = time.time()
            iter += 1

        iter = 0
        while GPIO.input(self.echo_pin) == 1:
            if iter > max_iter:
                return None
            pulse_end_time = time.time()
            iter += 1

        pulse_duration = pulse_end_time - pulse_start_time
        distance = (pulse_duration * 34300) / 2  # Speed of sound in cm/s
        return distance

    def cleanup(self):
        """Clean up GPIO settings."""
        GPIO.cleanup()

def run_uds_loop(uds, delay, callback, stop_event, mqtt_topic, daemon, device_name, pi):
    while not stop_event.is_set():
        distance = uds.get_distance()
        callback(distance, mqtt_topic, daemon, False, device_name, pi)
        time.sleep(delay)  # Delay between measurements
