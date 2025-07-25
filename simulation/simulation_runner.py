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

from state.buzzer_state import set_buzzer_mode
def simulate_all(daemon, mqtt_client, settings, threads, stop_event, alarm_manager, motion_handler, environment_handler):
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
        run_dht(settings.get('RDHT1', {}), threads, stop_event, daemon, env_handler=environment_handler)
        run_dht(settings.get('RDHT2', {}), threads, stop_event, daemon, env_handler=environment_handler)
        run_button(settings.get('DS2', {}), threads, stop_event, daemon, alarm_manager)
        run_uds(settings.get('DUS2', {}), threads, stop_event, daemon, motion_handler)
        run_pir(settings.get('DPIR2', {}), threads, stop_event, daemon, True, motion_handler)
        run_dht(settings.get('GDHT', {}), threads, stop_event, daemon, env_handler=environment_handler)
        run_lcd(settings.get('GLCD', {}), threads, stop_event, daemon, env_handler=environment_handler)
        run_gyroscope(settings.get('GSG', {}), threads, stop_event, daemon, alarm_manager)
        run_pir(settings.get('RPIR3', {}), threads, stop_event, daemon, False, motion_handler, alarm_manager)
        run_dht(settings.get('RDHT3', {}), threads, stop_event, daemon, environment_handler)
        run_pir(settings.get('RPIR4', {}), threads, stop_event, daemon, False, motion_handler,  alarm_manager)
        run_dht(settings.get('RDHT4', {}), threads, stop_event, daemon, environment_handler)
        run_buzzer(settings.get('BB', {}), threads, stop_event, daemon)
        run_segments(settings.get('B4SD', {}), threads, stop_event, daemon)
        run_infrared(settings.get('BIR', {}), threads, stop_event, daemon, mqtt_client)
        run_rgb_led(settings.get('BRGB', {}), threads, stop_event, daemon, mqtt_client)

        print("All components are being simulated!")
    except Exception as e:
        print(f"Error while simulating all components: {e}")

def handle_option(daemon,option, settings, threads, stop_event, mqtt_client, alarm_manager, motion_handler, environment_handler):

    if option == "1":
        run_keypad(settings.get('DMS', {}), threads, stop_event, daemon, alarm_manager, mode = "random")
    elif option == "2":
        run_led(settings.get('DL', {}), threads, stop_event, daemon)
    elif option == "3":
        run_buzzer(settings.get('DB', {}), threads, stop_event, daemon)
        set_buzzer_mode("random")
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
        run_dht(settings.get('RDHT1', {}), threads, stop_event, daemon, environment_handler)
    elif option == "10":
        run_dht(settings.get('RDHT2', {}), threads, stop_event, daemon, environment_handler)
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
        run_dht(settings.get('RDHT4', {}), threads, stop_event, daemon, environment_handler)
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
