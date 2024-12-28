import threading
import time
from mqtt import setup_mqtt_client
from settings import load_settings
from settings import load_settings
from daemon import SensorDaemon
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

daemon = None

def get_singleton_daemon(mqtt_client ,batch_interval):
    global daemon
    if daemon is None:
        daemon = SensorDaemon(mqtt_client, batch_interval)
    return daemon


def simulate_all(settings, threads, stop_event):
    """
    Simulate all components at once.
    """
    print("\nSimulating all components...")
    try:
        # Run all components
        run_keypad(settings.get('DMS', {}), threads, stop_event, daemon)
        run_led(settings.get('DL', {}), threads, stop_event, daemon)
        run_buzzer(settings.get('DB', {}), threads, stop_event, daemon)
        run_uds(settings.get('DUS1', {}), threads, stop_event, daemon)
        run_pir(settings.get('RPIR1', {}), threads, stop_event, daemon)
        run_pir(settings.get('RPIR2', {}), threads, stop_event, daemon)
        run_pir(settings.get('DPIR1', {}), threads, stop_event, daemon, True)
        run_button(settings.get('DS1', {}), threads, stop_event, daemon)
        run_dht(settings.get('RDHT1', {}), threads, stop_event, daemon)
        run_dht(settings.get('RDHT2', {}), threads, stop_event, daemon)
        run_button(settings.get('DS2', {}), threads, stop_event, daemon)
        run_uds(settings.get('DUS2', {}), threads, stop_event, daemon)
        run_pir(settings.get('DPIR2', {}), threads, stop_event, daemon, True)
        run_dht(settings.get('GDHT', {}), threads, stop_event, daemon)
        run_lcd(settings.get('GLCD', {}), threads, stop_event, daemon)
        run_gyroscope(settings.get('GSG', {}), threads, stop_event, daemon)
        run_pir(settings.get('RPIR3', {}), threads, stop_event, daemon)
        run_dht(settings.get('RDHT3', {}), threads, stop_event, daemon)
        run_pir(settings.get('RPIR4', {}), threads, stop_event, daemon)
        run_dht(settings.get('RDHT4', {}), threads, stop_event, daemon)
        run_buzzer(settings.get('BB', {}), threads, stop_event, daemon)
        run_segments(settings.get('B4SD', {}), threads, stop_event, daemon)
        run_infrared(settings.get('BIR', {}), threads, stop_event, daemon)
        run_rgb_led(settings.get('BRGB', {}), threads, stop_event, daemon)
        print("All components are being simulated!")
    except Exception as e:
        print(f"Error while simulating all components: {e}")
    

def menu(settings, threads, stop_event):
    """
    Display a menu to control specific devices.
    """
    print("\nDevice Control Menu:")
    print("-----------------------------------------------------------")

    # Section 1: Door-related devices
    print("1  - DMS   - Door Membrane Switch")
    print("2  - DL    - Door Light")
    print("3  - DB    - Door Buzzer")
    print("4  - DUS1  - UltraSonic Door Sensor")
    print("5  - RPIR1 - Door Motion Sensor")
    print("6  - RPIR2 - Motion Sensor")
    print("7  - DPIR1 - Door Motion Sensor")
    print("8  - DS1   - Door Button")
    print("9  - RDHT1 - Humidity-Temperature Sensor")
    print("10 - RDHT2 - Humidity-Temperature Sensor")

    # Section 2: Garage-related devices
    print("11 - DS2   - Door Sensor (Button)")
    print("12 - DUS2  - Door Ultrasonic Sensor")
    print("13 - DPIR2 - Door Motion Sensor")
    print("14 - GDHT  - Garage DHT")
    print("15 - GLCD  - Garage LCD")
    print("16 - GSG   - Gun Safe Gyro (Gyroscope)")
    print("17 - RPIR3 - Room PIR")
    print("18 - RDHT3 - Room DHT")

    # Section 3: Bedroom-related devices
    print("19 - RPIR4 - Room PIR")
    print("20 - RDHT4 - Room DHT")
    print("21 - BB    - Bedroom Buzzer")
    print("22 - B4SD  - Bedroom 4 Digit 7 Segment Display")
    print("23 - BIR   - Bedroom Infrared")
    print("24 - BRGB  - Bedroom RGB")
    print("25 - Simulate all components")

    print("X - Exit")

    while True:
        option = input("\nSelect an option: ").strip().upper()

        if option == "X":
            print("Exiting menu...")
            stop_event.set()
            break

        elif option == "1":
            run_keypad(settings.get('DMS', {}), threads, stop_event, daemon)
        elif option == "2":
            run_led(settings.get('DL', {}), threads, stop_event, daemon)
        elif option == "3":
            run_buzzer(settings.get('DB', {}), threads, stop_event, daemon)
        elif option == "4":
            run_uds(settings.get('DUS1', {}), threads, stop_event, daemon)
        elif option == "5":
            run_pir(settings.get('RPIR1', {}), threads, stop_event, daemon)
        elif option == "6":
            run_pir(settings.get('RPIR2', {}), threads, stop_event, daemon)
        elif option == "7":
            run_pir(settings.get('DPIR1', {}), threads, stop_event, daemon, True)
        elif option == "8":
            run_button(settings.get('DS1', {}), threads, stop_event, daemon)
        elif option == "9":
            run_dht(settings.get('RDHT1', {}), threads, stop_event, daemon)
        elif option == "10":
            run_dht(settings.get('RDHT2', {}), threads, stop_event, daemon)
        elif option == "11":
            run_button(settings.get('DS2', {}), threads, stop_event, daemon)
        elif option == "12":
            run_uds(settings.get('DUS2', {}), threads, stop_event, daemon)
        elif option == "13":
            run_pir(settings.get('DPIR2', {}), threads, stop_event, daemon, True)
        elif option == "14":
            run_dht(settings.get('GDHT', {}), threads, stop_event, daemon)
        elif option == "15":
            run_lcd(settings.get('GLCD', {}), threads, stop_event, daemon)
        elif option == "16":
            run_gyroscope(settings.get('GSG', {}), threads, stop_event, daemon)
        elif option == "17":
            run_pir(settings.get('RPIR3', {}), threads, stop_event, daemon)
        elif option == "18":
            run_dht(settings.get('RDHT3', {}), threads, stop_event, daemon)
        elif option == "19":
            run_pir(settings.get('RPIR4', {}), threads, stop_event, daemon)
        elif option == "20":
            run_dht(settings.get('RDHT4', {}), threads, stop_event, daemon)
        elif option == "21":
            run_buzzer(settings.get('BB', {}), threads, stop_event, daemon)
        elif option == "22":
            run_segments(settings.get('B4SD', {}), threads, stop_event, daemon)
        elif option == "23":
            run_infrared(settings.get('BIR', {}), threads, stop_event, daemon)
        elif option == "24":
            run_rgb_led(settings.get('BRGB', {}), threads, stop_event, daemon)
        elif option == "25":
            simulate_all(settings, threads, stop_event)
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
        menu(settings, threads, stop_event)
    except KeyboardInterrupt:
        print("\nStopping app...")
    finally:
        stop_event.set()
        for t in threads:
            t.join()