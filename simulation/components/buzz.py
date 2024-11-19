import threading
import time

from simulation.simulators.buzz import run_buzzer_simulator


def buzz_callback(state):
    """Callback to process the buzzer state."""
    t = time.localtime()
    print("=" * 20+" BUZZER SIMULATION "+"=" * 20)
    print(f"Timestamp: {time.strftime('%H:%M:%S', t)}")
    print(f"BUZZER state: {state}\n")


def run_buzzer(settings, threads, stop_event):
        if settings['simulated']:
            print("\nStarting buzzer simulator")
            dht1_thread = threading.Thread(target = run_buzzer_simulator, args=(2, buzz_callback, stop_event))
            dht1_thread.start()
            threads.append(dht1_thread)
            print("\nBuzzer simulator started")
        else:
            from simulation.sensors.buzz import run_buzzer_loop, Buzzer
            print("Starting buzzer loop")
            buzzer = Buzzer(settings['pin'])
            buzzer_thread = threading.Thread(target=run_buzzer_loop, args=(buzzer, 2, buzz_callback, stop_event))
            buzzer_thread.start()
            threads.append(buzzer_thread)
            print("Buzzer loop started")