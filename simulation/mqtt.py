import paho.mqtt.client as mqtt
import json

def setup_mqtt_client(mqtt_settings):
    """
    Set up the MQTT client and connect to the broker.

    Args:
        settings (dict): MQTT settings, e.g., {'host': 'localhost', 'port': 1883, 'topic': 'sensor/door', 'qos': 1}.
    
    Returns:
        mqtt.Client: Configured MQTT client.
    """
    client = mqtt.Client()
    client.connect(mqtt_settings['host'], mqtt_settings['port'], 60)  # Connect to MQTT broker
    return client

