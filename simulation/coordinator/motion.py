from coordinator.distance import DistanceBuffer
from state.led_state import set_led_mode, set_led_triggered
import threading
from components.led import led_callback

class MotionEventHandler:
    def __init__(self, mqtt_client, daemon, alarm_manager = None, people_counter=None):
        self.mqtt = mqtt_client
        self.counter = people_counter
        self.alarm_manager = alarm_manager
        self.daemon = daemon
        self.dus_buffers = {
            "DUS1": DistanceBuffer(),
            "DUS2": DistanceBuffer()
        }

    def handle_distance(self, sensor, value):
        if sensor in self.dus_buffers:
            self.dus_buffers[sensor].add(value)    

    def handle_motion(self, pir_sensor, message):
        pir_state = message.get("pir_state")
        if pir_state != "MOTION":
            return 

        if pir_sensor.startswith("RPIR") and self.counter.get_count() == 0 and self.alarm_manager :
            print(f"⚠️ Motion detected on {pir_sensor} but the building is empty — triggering alarm.")
            self.alarm_manager.handle_empty_motion(pir_sensor)

        if pir_sensor == "DPIR1":
            
            set_led_mode("manual")
            set_led_triggered(True)

            led_callback(
                led_state="ON",
                mqtt_topic="DL",
                daemon=self.daemon,
                simulated=True,
                device_name="DL",
                pi=1
            )

            print(f"Motion detected on DPIR1, 💡 LED turned ON for 10s")

            def turn_off_led():
                set_led_triggered(False)
                
                led_callback(
                    led_state="OFF",
                    mqtt_topic="DL",
                    daemon=self.daemon,
                    simulated=True,
                    device_name="DL",
                    pi=1
                )
    

            threading.Timer(10, turn_off_led).start()

            self._on_motion("DUS1", entry=True, location="PI 1")
            
        elif pir_sensor == "DPIR2":
            self._on_motion("DUS2", entry=True, location="GARAGE")

    def _on_motion(self, dus_sensor, entry, location):

        buffer = self.dus_buffers[dus_sensor]
        distances = buffer.get_recent()

        if len(distances) < 2:
            print(f"[{dus_sensor}] ⚠️ Not enough distance data.")
            return

        print(f"[{dus_sensor}] Recent distances: {distances}")

        if distances[0] > distances[-1]:
            print(f"📥 Person approaching the {location} door.")
            self.counter.person_entered()

        else:
            print(f"📤 Person moving away from the {location} door.")
            self.counter.person_exited()
