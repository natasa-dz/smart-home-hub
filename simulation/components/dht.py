import threading
import time

from simulation.simulators.dht import run_dht_simulator


def dht_callback(humidity, temperature, code):
    t = time.localtime()
    print("=" * 20+" DHT SIMULATION "+"=" * 20)
    print(f"Timestamp: {time.strftime('%H:%M:%S', t)}")
    print(f"Code: {code}")
    print(f"Humidity: {humidity}%")
    print(f"Temperature: {temperature}°C\n")



def run_dht(settings, threads, stop_event):
        if settings['simulated']:
            print("\nStarting dht1 simulator")
            dht1_thread = threading.Thread(target = run_dht_simulator, args=(2, dht_callback, stop_event))
            dht1_thread.start()
            threads.append(dht1_thread)
            print("\nDht1 simulator started")
        else:
            from simulation.sensors.dht import run_dht_loop, DHT
            print("Starting dht1 loop")
            dht = DHT(settings['pin'])
            dht1_thread = threading.Thread(target=run_dht_loop, args=(dht, 2, dht_callback, stop_event))
            dht1_thread.start()
            threads.append(dht1_thread)
            print("Dht1 loop started")