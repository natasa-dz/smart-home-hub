import time
import threading
from mpu6050 import mpu6050

try:
    import RPi.GPIO as GPIO
except ImportError:
    from simulation.gpio_mock import GPIO

class Gyroscope:
    """
    A class to monitor the MPU6050 gyroscope and accelerometer.
    """

    def __init__(self, sensor_address=0x68):
        """
        Initialize the gyroscope class with the I2C address of the MPU6050 sensor.

        Args:
            sensor_address (int): The I2C address of the MPU6050 sensor.
        """
        self.sensor = mpu6050(sensor_address)
        self.gyroscope_data = None
        self.accelerometer_data = None

    def read_data(self):
        """
        Reads the gyroscope and accelerometer data from the MPU6050 sensor.
        """
        # Get raw data from the sensor
        self.accelerometer_data = self.sensor.get_accel_data()
        self.gyroscope_data = self.sensor.get_gyro_data()

    def get_gyro_data(self):
        """
        Get the gyroscope data.

        Returns:
            dict: A dictionary with gyroscope data (x, y, z).
        """
        return self.gyroscope_data

    def get_accel_data(self):
        """
        Get the accelerometer data.

        Returns:
            dict: A dictionary with accelerometer data (x, y, z).
        """
        return self.accelerometer_data

    def cleanup(self):
        """Clean up the sensor and reset GPIO settings."""
        pass  # Nothing to clean up for the MPU6050 sensor in this case


def run_gyroscope_loop(gyroscope, delay, callback, stop_event):
    """
    Monitors the gyroscope and triggers the callback with the gyroscope data.

    Args:
        gyroscope (Gyroscope): The Gyroscope object.
        delay (float): The time delay between checking the gyroscope (in seconds).
        callback (function): The function to process gyroscope data.
        stop_event (threading.Event): Event to stop the loop when set.
    """
    while not stop_event.is_set():
        # Read the gyroscope data
        gyroscope.read_data()

        # Get the gyroscope data
        gyro_data = gyroscope.get_gyro_data()
        accel_data = gyroscope.get_accel_data()

        # If there's any change in data, invoke the callback
        if gyro_data or accel_data:
            callback(gyro_data, accel_data)

        # Wait for the specified delay before the next reading
        time.sleep(delay)  # Delay between checks


# Example callback function that handles the gyroscope data
def handle_gyroscope_data(gyro_data, accel_data):
    """
    Example callback function to handle gyroscope data.
    
    Args:
        gyro_data (dict): Gyroscope data (x, y, z).
        accel_data (dict): Accelerometer data (x, y, z).
    """
    print("Gyroscope Data: ", gyro_data)
    print("Accelerometer Data: ", accel_data)

