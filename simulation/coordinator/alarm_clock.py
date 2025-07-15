import time
import threading
from state.alarm_clock_state import set_alarm_active, is_alarm_active, get_alarm_time

class AlarmClockManager:
    def __init__(self):
        self._running = False

    def start(self):
        if self._running:
            return
        self._running = True
        threading.Thread(target=self._loop, daemon=True).start()

    def _loop(self):
        while self._running:
            now = time.strftime('%H:%M')
            target = get_alarm_time()
            if target and now == target and not is_alarm_active():
                self._trigger_alarm()
            time.sleep(5)

    def _trigger_alarm(self):
        print("⏰ Budilnik aktiviran!")
        set_alarm_active(True)
        self._blink_display()          # Počni da trepće

    def stop_alarm(self):
        print("🛑 Budilnik ugašen.")
        set_alarm_active(False)

    def _blink_display(self):
        def blink():
            while is_alarm_active():
                self.display_control_fn("WAKE", True)
                time.sleep(0.5)
                self.display_control_fn("", False)
                time.sleep(0.5)
        threading.Thread(target=blink, daemon=True).start()
