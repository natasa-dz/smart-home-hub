import time
from components.keypad import run_keypad
from state.alarm_clock_state import set_alarm_active
from simulation_globals import (
    settings, mqtt_client, threads, stop_event,
    alarm_manager, motion_handler, environment_handler, daemon
)
from coordinator.alarm_clock import AlarmClockManager
from simulation_runner import handle_option, simulate_all

def menu(settings, threads, stop_event, mqtt_client, alarm_manager = None, motion_handler = None, environment_handler = None):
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

                handle_option(daemon, option, settings, threads, stop_event, mqtt_client, alarm_manager, motion_handler, environment_handler)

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
                handle_option(daemon,str(int(option) + 10), settings, threads, stop_event, mqtt_client, alarm_manager, motion_handler, environment_handler)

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
                handle_option(daemon, str(int(option) + 18), settings, threads, stop_event, mqtt_client, alarm_manager, motion_handler, environment_handler)
       
        elif room_choice == "4":
            simulate_all(daemon, mqtt_client, settings, threads, stop_event, alarm_manager, motion_handler, environment_handler)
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
    
    try:
        menu(settings, threads, stop_event, mqtt_client, alarm_manager, motion_handler, environment_handler=environment_handler)
    except KeyboardInterrupt:
        print("\nStopping app...")
    finally:
        stop_event.set()
        for t in threads:
            t.join()