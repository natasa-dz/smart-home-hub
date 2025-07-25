from coordinator.motion import MotionEventHandler
from coordinator.environment import EnvironmentDisplayHandler
from coordinator.alarm import AlarmManager
from coordinator.counter import PeopleCounter
from coordinator.alarm_clock import AlarmClockManager

import threading

from mqtt import setup_mqtt_client
from settings import load_settings
from daemon import SensorDaemon

import threading
# 🔧 Učitavanje podešavanja
settings = load_settings()

# 📡 MQTT
mqtt_client = setup_mqtt_client(settings["MQTT"])

# 🧵 Threading
threads = []
stop_event = threading.Event()

# 👤 Brojač ljudi
people_counter = PeopleCounter()



_daemon_instance = None

def get_singleton_daemon(mqtt_client, batch_interval):
    global _daemon_instance
    if _daemon_instance is None:
        _daemon_instance = SensorDaemon(mqtt_client, batch_interval)
        _daemon_instance.start()
    return _daemon_instance

daemon = get_singleton_daemon(mqtt_client, settings['BATCH_INTERVAL'])

alarm_manager = AlarmManager("1234", mqtt_client, daemon, people_counter, settings, threads, stop_event)

motion_handler = MotionEventHandler(mqtt_client, daemon=daemon, alarm_manager=alarm_manager, people_counter=people_counter)

environment_handler = EnvironmentDisplayHandler()
print("Environment handler: ", environment_handler)
alarm_clock_manager = AlarmClockManager()
