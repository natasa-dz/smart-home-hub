import paho.mqtt.client as mqtt
import requests

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Connected to MQTT Broker!")
        client.subscribe("#")
    else:
        print(f"Failed to connect, return code {rc}")

def on_disconnect(client, userdata, rc):
    print(f"Disconnected with result code {rc}")

def on_message(client, userdata, msg):
    try:
        payload = {
            "topic": msg.topic,
            "value": msg.payload.decode()
        }
        requests.post("http://localhost:5000/publish", json=payload)
    except Exception as e:
        print(f"Error forwarding message to Flask: {e}")

def setup_mqtt_client(mqtt_settings):
    client = mqtt.Client()
    client.on_connect = on_connect
    client.on_disconnect = on_disconnect
    client.on_message = on_message
    client.connect(mqtt_settings['host'], mqtt_settings['port'], 60)
    client.loop_start()
    return client
