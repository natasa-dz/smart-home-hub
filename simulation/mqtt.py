import paho.mqtt.client as mqtt
import requests

def setup_mqtt_client(mqtt_settings):
    """
    Set up the MQTT client and connect to the broker.

    Args:
        settings (dict): MQTT settings, e.g., {'host': 'localhost', 'port': 1883, 'topic': 'sensor/door', 'qos': 1}.
    
    Returns:
        mqtt.Client: Configured MQTT client.
    """
    client = mqtt.Client()
    client.on_message = on_message
    client.connect(mqtt_settings['host'], mqtt_settings['port'], 60)  # Connect to MQTT broker
    client.subscribe("#")  
    client.loop_start()
    return client


def on_message(client, userdata, msg):
    try:
        payload = {
            "topic": msg.topic,
            "value": msg.payload.decode()
        }
        requests.post("http://localhost:5000/publish", json=payload)  # Send data to Flask
    except Exception as e:
        print(f"Error forwarding message to Flask: {e}")

    # print(f"Received message on topic {msg.topic}: {msg.payload.decode()}")

