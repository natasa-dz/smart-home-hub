import time
import threading
from state.alarm_clock_state import set_alarm_active, is_alarm_active, get_alarm_time
from state.buzzer_state import set_buzzer_mode
from components.buzz import buzz_callback
class AlarmClockManager:
    def __init__(self, mqtt_client = None,daemon = None):
        self._running = False
        self._alarm_triggered_today = False
        self._last_triggered_date = None
        self.daemon = daemon
        self.mqtt_client = mqtt_client

    def start(self):
        if self._running:
            return
        self._running = True
        threading.Thread(target=self._loop, daemon=True).start()

    def _loop(self):
        while self._running:
            now = time.strftime('%H:%M')
            today = time.strftime('%Y-%m-%d')
            target = get_alarm_time()
            print("Target: ", target, ", Now: ", now, ", is active: ", is_alarm_active())
            if target and now == target and not is_alarm_active():
                if not self._alarm_triggered_today or self._last_triggered_date != today:
                    self._trigger_alarm()
                    self._alarm_triggered_today = True
                    self._last_triggered_date = today
            time.sleep(5)

    def _trigger_alarm(self):
        print("⏰ Budilnik aktiviran!")
        set_alarm_active(True)
        set_buzzer_mode("manual")

        buzz_callback(
        state="ON",
        mqtt_topic="BB",
        daemon=self.daemon,
        simulated=True,
        device_name="BB",
        pi=1)

        
    def stop_alarm(self):
        print("🛑 Budilnik ugašen.")

        buzz_callback(
        state="OFF",
        mqtt_topic="BB",
        daemon=self.daemon,
        simulated=True,
        device_name="BB",
        pi=1)

        set_alarm_active(False)
        

    def reset_alarm_flag(self):
        """Poziva se kada korisnik postavi novo vreme."""
        self._alarm_triggered_today = False
        self._last_triggered_date = None    
