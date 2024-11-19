import threading
import time
from simulation.simulators.keypad import run_keypad_simulator  # Adjust import path as needed


def keypad_callback(key):
    """Callback to process the key press."""
    t = time.localtime()
    print("=" * 20+" KEYPAD SIMULATION "+"=" * 20)
    print(f"Timestamp: {time.strftime('%H:%M:%S', t)}")
    print(f"Key pressed: {key}\n")


def run_keypad(settings, threads, stop_event):
    if settings['simulated']:
        print("\nStarting keypad simulator")
        keypad_thread = threading.Thread(target=run_keypad_simulator, args=(2, keypad_callback, stop_event))
        keypad_thread.start()
        threads.append(keypad_thread)
        print("\nKeypad simulator started")
    else:
        from simulation.sensors.keypad import run_keypad_loop, Keypad
        print("Starting keypad loop")
        keypad = Keypad(settings['row_pins'], settings['col_pins'], settings['characters'])
        keypad_thread = threading.Thread(target=run_keypad_loop, args=(keypad, 2, keypad_callback, stop_event))
        keypad_thread.start()
        threads.append(keypad_thread)
        print("Keypad loop started")
