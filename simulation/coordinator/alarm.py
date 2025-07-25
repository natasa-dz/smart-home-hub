import threading
import time
from datetime import datetime
from state.buzzer_state import set_buzzer_mode, set_alarm_active
from components.buzz import buzz_callback

class AlarmManager:
    def __init__(self, correct_pin, mqtt_client, daemon, people_counter, settings, threads, stop_event):
        self.correct_pin = correct_pin
        self.last_pin_time = None

        self.mqtt = mqtt_client
        self.daemon = daemon
        self.counter = people_counter

        self.alarm_active = False     
        self.alarm_triggered = False
        self.lock = threading.Lock()

        self.settings = settings
        self.threads = threads
        self.stop_event = stop_event

        self.open_timers = {}     
        self.open_states = {} 

    def handle_empty_motion(self, sensor_name):
        with self.lock:
            print("Person count: ", self.counter.get_count())
            if self.counter.get_count() == 0:
                print(f"⚠️ Motion detected by {sensor_name} while building is empty — triggering ALARM!")
                self._start_alarm()

    def handle_gyro_alert(self, sensor_name):
        with self.lock:
            print(f"⚠️ Significant movement detected by GSG ({sensor_name}) — triggering ALARM!")
            self._start_alarm()

    def arm_alarm(self, delay=10):

        if self.alarm_active:
            print("🔁 Alarm already armed.")
            return


        def delayed_activation():
            time.sleep(delay)
            with self.lock:
                self.alarm_active = True
                self._log_state("ALARM_ARMED")
                print("🔒 Alarm has been ARMED.")

        threading.Thread(target=delayed_activation).start()

    def disarm_alarm(self):
        with self.lock:
            self.alarm_active = False
            if self.alarm_triggered:
                self._stop_alarm()
            self._log_state("ALARM_DISARMED")
            print("🔓 Alarm has been DISARMED.")

    def _pin_entered_recently(self, threshold=5):
        return self.last_pin_time and (time.time() - self.last_pin_time <= threshold)


    def handle_pin_entry(self, pin):
        self.last_pin_time = time.time()

        if pin == self.correct_pin:
            if self.alarm_triggered:
                print("🔐 Correct PIN entered — stopping triggered alarm.")
                self.disarm_alarm()
            elif self.alarm_active:
                print("🔐 Correct PIN entered — deactivating armed alarm.")
                self.disarm_alarm()
            else:
                print("✅ Correct PIN entered — arming alarm with delay.")
                self.arm_alarm()
        else:
            print("❌ Incorrect PIN entered.")


    def handle_door_event(self, sensor_name):
        with self.lock:
            if self.alarm_active and not self.alarm_triggered:
                print(f"🚪 {sensor_name} opened while system armed.")
                def check_pin_timeout():
                    with self.lock:
                        if not self._pin_entered_recently():
                            print("❌ No valid PIN entered within 5s — triggering alarm.")
                            self._start_alarm()
                        else:
                            print("✅ PIN recently entered. No alarm triggered.")

                threading.Timer(5, check_pin_timeout).start()

    def _start_alarm(self):

        self.alarm_active = True
        self.alarm_triggered = True
        print("ALARM ACTIVE/TRIGGERED: ", self.alarm_active, "/ ", self.alarm_triggered)

        set_alarm_active(True)  
        set_buzzer_mode("manual")    

        buzz_callback(
        state="ON",
        mqtt_topic="DB",
        daemon=self.daemon,
        simulated=True,
        device_name="DB",
        pi=1)

        buzz_callback(
        state="ON",
        mqtt_topic="BB",
        daemon=self.daemon,
        simulated=True,
        device_name="BB",
        pi=1)


        self._log_state("ALARM_TRIGGERED")
        
        print("🚨 Alarm TRIGGERED — Buzzers activated.")

    def _stop_alarm(self):
        set_buzzer_mode("manual")
        set_alarm_active(False)

        buzz_callback(
        state="OFF",
        mqtt_topic="DB",
        daemon=self.daemon,
        simulated=True,
        device_name="DB",
        pi=1)

        buzz_callback(
        state="OFF",
        mqtt_topic="BB",
        daemon=self.daemon,
        simulated=True,
        device_name="BB",
        pi=1)

        self.alarm_triggered = False
        self.alarm_active = False

        print("🛑 Alarm STOPPED — Buzzers deactivated.")

    def _log_state(self, state):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        message = {
            "timestamp": timestamp,
            "state": state,
            "device": "ALARM",
            "simulated": True,
            "pi": 1
        }
        self.daemon.add_data(message, "ALARM")

    def handle_door_state(self, sensor_name, state):
        """
        Monitors DS sensors. If PRESSED (door open) for more than 5s — trigger alarm.
        """
        with self.lock:
            self.open_states[sensor_name] = state

            if state == "PRESSED":
                if sensor_name not in self.open_timers:
                    timer = threading.Timer(5, lambda: self._check_door_stuck_open(sensor_name))
                    self.open_timers[sensor_name] = timer
                    timer.start()

            elif state == "RELEASED":
                if sensor_name in self.open_timers:
                    self.open_timers[sensor_name].cancel()
                    del self.open_timers[sensor_name]

                if self.alarm_triggered:
                    self._stop_alarm()

    def _check_door_stuck_open(self, sensor_name):
        with self.lock:
            if self.open_states.get(sensor_name) == "PRESSED":
                print(f"Doors{sensor_name} has been OPENED for more than 5 seconds — triggering ALARM.")
                self._start_alarm()
            self.open_timers.pop(sensor_name, None)
