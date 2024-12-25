import threading
from settings import load_settings
from mqtt import setup_mqtt_client
import time
from components.dht import run_dht
from components.button import run_button
from components.buzz import run_buzzer
from components.keypad import run_keypad
from components.led import run_led
from components.pir import run_pir
from components.uds import run_uds
from components.dht import run_dht
from components.lcd import run_lcd
from components.gyroscope import run_gyroscope
from components.bs4d import run_segments
from components.infrared import run_infrared
from components.rgb_led import run_rgb_led

import threading
from settings import load_settings
from daemon import SensorDaemon
import time
from components.dht import run_dht
from components.button import run_button
from components.buzz import run_buzzer
from components.keypad import run_keypad
from components.led import run_led
from components.pir import run_pir
from components.uds import run_uds


daemon = None

# def simulate_all(settings, threads, stop_event):
#     """
#     Simulate all components at once.
#     """
#     print("\nSimulating all components...")
#     try:
#         # Start all simulations
#         run_keypad(settings.get('DMS1', {}), threads, stop_event)
#         run_led(settings.get('DL', {}), threads, stop_event)
#         run_buzzer(settings.get('DB', {}), threads, stop_event)
#         run_uds(settings.get('DUS1', {}), threads, stop_event)
#         run_pir(settings.get('RPIR1', {}), threads, stop_event)
#         run_pir(settings.get('RPIR2', {}), threads, stop_event)
#         run_pir(settings.get('DPIR1', {}), threads, stop_event, True)
#         run_button(settings.get('DS1', {}), threads, stop_event)
#         run_dht(settings.get('RDHT1', {}), threads, stop_event)
#         run_dht(settings.get('RDHT2', {}), threads, stop_event)
#         print("All components are being simulated!")
#     except Exception as e:
#         print(f"Error while simulating all components: {e}")


def get_singleton_daemon(mqtt_client ,batch_interval):
    global daemon
    if daemon is None:
        daemon = SensorDaemon(mqtt_client, batch_interval)
    return daemon


def menu(settings, threads, stop_event, mqtt_client):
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


    # print("11 - Simulate All Components")


    print("X - Exit")

    while True:

        option = input("\nSelect an option: ").strip().upper()
        if option == "X":
            print("Exiting menu...")
            stop_event.set()
            break

        elif option == "1":
            run_pir(settings.get('RPIR4', {}), threads, stop_event, daemon)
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
       # elif option == "11":  # New option to simulate all components
        #     simulate_all(settings, threads, stop_event)
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    print('Starting app\n')
    settings = load_settings()
    mqtt_client = setup_mqtt_client(settings["MQTT"])
    threads = []
    stop_event = threading.Event()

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
