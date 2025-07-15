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

from coordinator.motion import MotionEventHandler
from coordinator.environment import EnvironmentDisplayHandler
from coordinator.alarm import AlarmManager
from coordinator.counter import PeopleCounter
from coordinator.alarm_clock import AlarmClockManager
from state.alarm_clock_state import set_alarm_active

daemon = None

def get_singleton_daemon(mqtt_client ,batch_interval):
    global daemon
    if daemon is None:
        daemon = SensorDaemon(mqtt_client, batch_interval)
    return daemon


def simulate_all(settings, threads, stop_event, alarm_manager, motion_handler, environment_handler):
    """
    Simulate all components at once.
    """
    print("\nSimulating all components...")
    try:
        run_keypad(settings.get('DMS', {}), threads, stop_event, daemon, alarm_manager, mode = "pin")
        run_led(settings.get('DL', {}), threads, stop_event, daemon)
        run_buzzer(settings.get('DB', {}), threads, stop_event, daemon)
        run_uds(settings.get('DUS1', {}), threads, stop_event, daemon, motion_handler)
        run_pir(settings.get('RPIR1', {}), threads, stop_event, daemon, False, motion_handler, alarm_manager)
        run_pir(settings.get('RPIR2', {}), threads, stop_event, daemon, False, motion_handler, alarm_manager)
        run_pir(settings.get('DPIR1', {}), threads, stop_event, daemon, True, motion_handler)
        run_button(settings.get('DS1', {}), threads, stop_event, daemon, alarm_manager)
        run_dht(settings.get('RDHT1', {}), threads, stop_event, daemon)
        run_dht(settings.get('RDHT2', {}), threads, stop_event, daemon)
        run_button(settings.get('DS2', {}), threads, stop_event, daemon, alarm_manager)
        run_uds(settings.get('DUS2', {}), threads, stop_event, daemon, motion_handler)
        run_pir(settings.get('DPIR2', {}), threads, stop_event, daemon, True, motion_handler)
        run_dht(settings.get('GDHT', {}), threads, stop_event, daemon, environment_handler)
        run_lcd(settings.get('GLCD', {}), threads, stop_event, daemon, environment_handler)
        run_gyroscope(settings.get('GSG', {}), threads, stop_event, daemon, alarm_manager)
        run_pir(settings.get('RPIR3', {}), threads, stop_event, daemon, False, motion_handler, alarm_manager)
        run_dht(settings.get('RDHT3', {}), threads, stop_event, daemon)
        run_pir(settings.get('RPIR4', {}), threads, stop_event, daemon, False, motion_handler,  alarm_manager)
        run_dht(settings.get('RDHT4', {}), threads, stop_event, daemon)
        run_buzzer(settings.get('BB', {}), threads, stop_event, daemon)
        run_segments(settings.get('B4SD', {}), threads, stop_event, daemon)
        run_infrared(settings.get('BIR', {}), threads, stop_event, daemon, mqtt_client)
        run_rgb_led(settings.get('BRGB', {}), threads, stop_event, daemon, mqtt_client)

        print("All components are being simulated!")
    except Exception as e:
        print(f"Error while simulating all components: {e}")

def handle_option(option, settings, threads, stop_event, mqtt_client, alarm_manager, motion_handler):

    if option == "1":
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
    elif option == "11":
        run_button(settings.get('DS2', {}), threads, stop_event, daemon, alarm_manager)
    elif option == "12":
        run_uds(settings.get('DUS2', {}), threads, stop_event, daemon, motion_handler)
    elif option == "13":
        run_pir(settings.get('DPIR2', {}), threads, stop_event, daemon, True, motion_handler)
    elif option == "14":
        run_dht(settings.get('GDHT', {}), threads, stop_event, daemon, environment_handler)
    elif option == "15":
        run_lcd(settings.get('GLCD', {}), threads, stop_event, daemon, environment_handler)
    elif option == "16":
        run_gyroscope(settings.get('GSG', {}), threads, stop_event, daemon, alarm_manager)
    elif option == "17":
        run_pir(settings.get('RPIR3', {}), threads, stop_event, daemon, False, motion_handler, alarm_manager)
    elif option == "18":
        run_dht(settings.get('RDHT3', {}), threads, stop_event, daemon)
    elif option == "19":
        run_pir(settings.get('RPIR4', {}), threads, stop_event, daemon, False, motion_handler,  alarm_manager)
    elif option == "20":
        run_dht(settings.get('RDHT4', {}), threads, stop_event, daemon)
    elif option == "21":
        run_buzzer(settings.get('BB', {}), threads, stop_event, daemon)
    elif option == "22":
        run_segments(settings.get('B4SD', {}), threads, stop_event, daemon)
    elif option == "23":
        run_infrared(settings.get('BIR', {}), threads, stop_event, daemon, mqtt_client)
    elif option == "24":
        run_rgb_led(settings.get('BRGB', {}), threads, stop_event, daemon, mqtt_client)
    else:
        print("Invalid option. Please try again.")

def menu(settings, threads, stop_event, mqtt_client, alarm_manager = None, motion_handler = None):
    """
    Display a top-level menu to select rooms or simulate all components.
    Then display room-specific devices.
    """
    while True:
        print("\nMain Menu - Select Room:")
        print("-----------------------------------------------------------")
        print("1 - PI 1")
        print("2 - PI 2")
        print("3 - PI 3")
        print("4 - Simulate All Devices")
        print("5 - Alarm Clock Test")
        print("X - Exit")

        room_choice = input("\nChoose a room or action: ").strip().upper()

        if room_choice == "X":
            print("Exiting program...")
            stop_event.set()
            break

        elif room_choice == "1":
            while True:
                print("\nPI 1:\n")
                print("1 - DMS   - Door Membrane Switch")
                print("2 - DL    - Door Light")
                print("3 - DB    - Door Buzzer")
                print("4 - DUS1  - UltraSonic Door Sensor")
                print("5 - RPIR1 - Room PIR")
                print("6 - RPIR2 - Room PIR")
                print("7 - DPIR1 - Door Motion Sensor")
                print("8 - DS1   - Door Button")
                print("9 - RDHT1 - Humidity-Temperature Sensor")
                print("10 - RDHT2 - Humidity-Temperature Sensor")
                print("B - Back\n")

                option = input("Select a device: ").strip().upper()
                if option == "B":
                    break

                if option == "1":
                    print("\n--- DMS Keypad Mode ---")
                    print("1 - Simulate PIN entry")
                    print("2 - Simulate random keys")
                    print("3 - Manual PIN entry")
                    print("B - Back\n")

                    sub_option = input("Choose DMS mode: ").strip().upper()
                    if sub_option == "1":
                        print("🔢 Simulating valid PIN entry...")
                        run_keypad(settings["DMS"], threads, stop_event, daemon, alarm_manager, mode="pin")
                    elif sub_option == "2":
                        print("🎲 Simulating random keypresses...")
                        run_keypad(settings["DMS"], threads, stop_event, daemon, alarm_manager, mode="random")
                    elif sub_option == "3":
                        pin = input("Enter PIN to send: ").strip()
                        alarm_manager.handle_pin_entry(pin)
                    elif sub_option == "B":
                        continue
                    else:
                        print("⚠️ Invalid DMS option.")
                    continue

                handle_option(option, settings, threads, stop_event, mqtt_client, alarm_manager, motion_handler)

        elif room_choice == "2":
            while True:
                print("\n PI 2:\n")
                print("1 - DS2   - Door Button")
                print("2 - DUS2  - Door Ultrasonic Sensor")
                print("3 - DPIR2 - Door Motion Sensor")
                print("4 - GDHT  - Garage DHT")
                print("5 - GLCD  - Garage LCD")
                print("6 - GSG   - Gun Safe Gyro")
                print("7 - RPIR3 - Room PIR")
                print("8 - RDHT3 - Room DHT")
                print("B - Back\n")

                option = input("Select a device: ").strip().upper()
                if option == "B":
                    break

                # Offset by 10 to use same handler
                handle_option(str(int(option) + 10), settings, threads, stop_event, mqtt_client, alarm_manager, motion_handler)

        elif room_choice == "3":
            while True:
                print("\nPI 3:\n")
                print("1 - RPIR4 - Room PIR")
                print("2 - RDHT4 - Room DHT")
                print("3 - BB    - Bedroom Buzzer")
                print("4 - B4SD  - 4 Digit Display")
                print("5 - BIR   - Infrared Sensor")
                print("6 - BRGB  - RGB LED")
                print("B - Back\n")

                option = input("Select a device: ").strip().upper()
                if option == "B":
                    break

                # Offset by 18 to use same handler
                handle_option(str(int(option) + 18), settings, threads, stop_event, mqtt_client, alarm_manager, motion_handler)
       
        elif room_choice == "4":
            simulate_all(settings, threads, stop_event, alarm_manager, motion_handler, environment_handler)
            continue


        elif room_choice == "5":

            alarm = AlarmClockManager()
            print(">>> STARTING MANUAL ALARM TEST <<<")
            
            set_alarm_active(True)
            alarm.start()  

            time.sleep(5)      

            alarm.stop_alarm()

            print(">>> ALARM TEST COMPLETED <<<")



if __name__ == "__main__":

    settings = load_settings()
    mqtt_client = setup_mqtt_client(settings["MQTT"])
    threads = []
    stop_event = threading.Event()

    correct_pin = "1234"
    people_counter = PeopleCounter()

    daemon = get_singleton_daemon(mqtt_client, settings['BATCH_INTERVAL'])
    daemon.start()

    alarm_manager = AlarmManager(correct_pin, mqtt_client, daemon, people_counter, settings, threads, stop_event)

    motion_handler = MotionEventHandler(mqtt_client, alarm_manager, people_counter)

    environment_handler = EnvironmentDisplayHandler()

    alarm_clock_manager = AlarmClockManager()

    try:
        menu(settings, threads, stop_event, mqtt_client, alarm_manager, motion_handler)
    except KeyboardInterrupt:
        print("\nStopping app...")
    finally:
        stop_event.set()
        for t in threads:
            t.join()