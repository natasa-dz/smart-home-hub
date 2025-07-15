import threading
from mqtt import setup_mqtt_client
from settings import load_settings
from daemon import SensorDaemon
from components.pir import run_pir
from components.uds import run_uds
from components.lcd import run_lcd
from components.gyroscope import run_gyroscope
from components.dht import run_dht
from components.button import run_button

from coordinator.motion import MotionEventHandler
from coordinator.alarm import AlarmManager
from coordinator.counter import PeopleCounter
from coordinator.environment import EnvironmentDisplayHandler 


daemon = None

def get_singleton_daemon(mqtt_client ,batch_interval):
    global daemon
    if daemon is None:
        daemon = SensorDaemon(mqtt_client, batch_interval)
    return daemon


def menu(settings, threads, stop_event, alarm_manager = None, motion_handler = None, environment_handler = None):
    """
    Display a menu to control specific devices.
    """
    print("\nDevice Control Menu:")
    print("-----------------------------------------------------------")
    print("1 - DS2   - Door Sensor (Button)")
    print("2 - DUS2  - Door Ultrasonic Sensor")
    print("3 - DPIR2 - Door Motion Sensor")

    print("4 - GDHT  - Garage DHT")
    print("5 - GLCD  - Garage LCD")
    print("6 - GSG   - Gun Safe Gyro (Gyroscope)")

    print("7 - RPIR3 - Room PIR")
    print("8 - RDHT3 - Room DHT")

    print("X - Exit")

    while True:

        option = input("\nSelect an option: ").strip().upper()
        if option == "X":
            print("Exiting menu...")
            stop_event.set()
            break

        elif option == "1":
            run_button(settings.get('DS2', {}), threads, stop_event, daemon, alarm_manager)
        elif option == "2":
            run_uds(settings.get('DUS2', {}), threads, stop_event, daemon, motion_handler)
        elif option == "3":
            run_pir(settings.get('DPIR2', {}), threads, stop_event, daemon, True, motion_handler)
        elif option == "4":
            run_uds(settings.get('GDHT', {}), threads, stop_event, daemon)
        elif option == "5":
            run_lcd(settings.get('GLCD', {}), threads, stop_event, daemon, environment_handler)
        elif option == "6":
            run_gyroscope(settings.get('GSG', {}), threads, stop_event, daemon, alarm_manager)
        elif option == "7":
            run_pir(settings.get('RPIR3', {}), threads, stop_event, daemon)
        elif option == "8":
            run_dht(settings.get('RDHT3', {}), threads, stop_event, daemon)
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    print('Starting app\n')
    settings = load_settings()
    mqtt_client = setup_mqtt_client(settings["MQTT"])
    threads = []
    stop_event = threading.Event()

    correct_pin = "1234"
    people_counter = PeopleCounter()


    alarm_manager = AlarmManager(correct_pin, mqtt_client, daemon, people_counter, settings, threads, stop_event)

    motion_handler = MotionEventHandler(mqtt_client, alarm_manager, people_counter)

    environment_handler = EnvironmentDisplayHandler()

    daemon = get_singleton_daemon(mqtt_client, settings['BATCH_INTERVAL'])
    daemon.start()
    try:
        menu(settings, threads, stop_event, mqtt_client)
    except KeyboardInterrupt:
        print("\nStopping app...")
    finally:
        stop_event.set()
        for t in threads:
            t.join()
