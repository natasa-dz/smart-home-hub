import threading
from settings import load_settings
from mqtt import setup_mqtt_client
from components.dht import run_dht
from components.buzz import run_buzzer
from components.pir import run_pir
from components.dht import run_dht
from components.bs4d import run_segments
from components.infrared import run_infrared
from components.rgb_led import run_rgb_led
from daemon import SensorDaemon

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


def menu(settings, threads, stop_event, motion_handler = None, alarm_manager = None):
    """
    Display a menu to control specific devices.
    """
    print("\nDevice Control Menu:")
    print("-----------------------------------------------------------")
    print("1 - RPIR4  - Room PIR")
    print("2 - RDHT4  - Room DHT")
    print("3 - BB     - Bedroom Buzzer")
    print("4 - B4SD   - Bedroom 4 Digit 7 Segment Display")
    print("5 - BIR    - Bedroom Infrared")
    print("6 - BRGB   - Bedroom RGB")

    print("X - Exit")

    while True:

        option = input("\nSelect an option: ").strip().upper()
        if option == "X":
            print("Exiting menu...")
            stop_event.set()
            break

        elif option == "1":
            run_pir(settings.get('RPIR4', {}), threads, stop_event, daemon, False, motion_handler,  alarm_manager)
        elif option == "2":
            run_dht(settings.get('RDHT4', {}), threads, stop_event, daemon)
        elif option == "3":
            run_buzzer(settings.get('BB', {}), threads, stop_event, daemon)
        elif option == "4":
            run_segments(settings.get('B4SD', {}), threads, stop_event, daemon)
        elif option == "5":
            run_infrared(settings.get('BIR', {}), threads, stop_event, daemon)
        elif option == "6":
            run_rgb_led(settings.get('BRGB', {}), threads, stop_event, daemon)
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
