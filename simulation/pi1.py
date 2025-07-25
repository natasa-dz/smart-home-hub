import threading
from settings import load_settings
from mqtt import setup_mqtt_client
from components.dht import run_dht
from components.button import run_button
from components.buzz import run_buzzer
from components.keypad import run_keypad
from components.led import run_led
from components.pir import run_pir
from components.uds import run_uds
from daemon import SensorDaemon

from coordinator.motion import MotionEventHandler
from coordinator.alarm import AlarmManager
from coordinator.counter import PeopleCounter

daemon = None

def get_singleton_daemon(mqtt_client ,batch_interval):
    global daemon
    if daemon is None:
        daemon = SensorDaemon(mqtt_client, batch_interval)
    return daemon


def menu(settings, threads, stop_event, alarm_manager = None, motion_handler = None):
    """
    Display a menu to control specific devices.
    """
    print("\nDevice Control Menu:")
    print("-----------------------------------------------------------")
    print("1 - DMS - Door Membrane Switch")
    print("2 - DL  - Door Light")
    print("3 - DB  - Door Buzzer")

    print("4 - DUS1 - UltraSonic Door Sensor")

    print("5 - RPIR1 - Motion Sensor")
    print("6 - RPIR2 - Motion Sensor")
    print("7 - DPIR1 - Door Motion Sensor")

    print("8 - DS1  - Door Button")

    print("9 - RDHT1 - Humidity-Temperature Sensor")
    print("10 - RDHT2- Humidity-Temperature Sensor")
    # print("11 - Simulate All Components")


    print("X - Exit")

    while True:

        option = input("\nSelect an option: ").strip().upper()
        if option == "X":
            print("Exiting menu...")
            stop_event.set()
            break

        elif option == "1":
            run_keypad(settings.get('DMS', {}), threads, stop_event, daemon, alarm_manager, mode = "pin")
        elif option == "2":
            run_led(settings.get('DL', {}), threads, stop_event, daemon)
        elif option == "3":
            run_buzzer(settings.get('DB', {}), threads, stop_event, daemon)
        elif option == "4":
            run_uds(settings.get('DUS1', {}), threads, stop_event, daemon, motion_handler)
        elif option == "5":
            run_pir(settings.get('RPIR1', {}), threads, stop_event, daemon, False, motion_handler, alarm_manager)
        elif option == "6":
            run_pir(settings.get('RPIR2', {}), threads, stop_event, daemon, False, motion_handler, alarm_manager)
        elif option == "7":
            run_pir(settings.get('DPIR1', {}), threads, stop_event, daemon, True, motion_handler)
        elif option == "8":
            run_button(settings.get('DS1', {}), threads, stop_event, daemon, alarm_manager)
        elif option == "9":
            run_dht(settings.get('RDHT1', {}), threads, stop_event, daemon)
        elif option == "10":
            run_dht(settings.get('RDHT2', {}), threads, stop_event, daemon)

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

    motion_handler = MotionEventHandler(mqtt_client, alarm_manager, people_counter, daemon)


    daemon = get_singleton_daemon(mqtt_client, settings['BATCH_INTERVAL'])
    daemon.start()
    try:
        menu(settings, threads, stop_event, mqtt_client, alarm_manager, motion_handler)
    except KeyboardInterrupt:
        print("\nStopping app...")
    finally:
        stop_event.set()
        for t in threads:
            t.join()
