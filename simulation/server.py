from flask import Flask, request, jsonify
from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.write_api import SYNCHRONOUS
from settings import load_settings
import json


# Globalne promenljive
INFLUX_CLIENT = None
INFLUX_WRITE_API = None
APP = Flask(__name__)

INFLUX_BUCKET = None
INFLUX_URL = None
INFLUX_TOKEN = None
INFLUX_ORG = None


def initialize_server(settings, FLASK_PORT):
    global INFLUX_CLIENT, INFLUX_WRITE_API, INFLUX_BUCKET, INFLUX_URL, INFLUX_TOKEN, INFLUX_ORG

    # Postavljanje konfiguracije
    INFLUX_URL = settings['URL']
    INFLUX_TOKEN = settings['TOKEN']
    INFLUX_ORG = settings['ORG']
    INFLUX_BUCKET = settings['BUCKET']

    # Create InfluxDB client
    INFLUX_CLIENT = InfluxDBClient(url=INFLUX_URL, token=INFLUX_TOKEN, org=INFLUX_ORG, timeout=60000)

    # Create bucket
    create_influxdb_bucket()

    # Set write API
    INFLUX_WRITE_API = INFLUX_CLIENT.write_api(write_options=SYNCHRONOUS)
    # Start server
    APP.run(debug=True, host="0.0.0.0", port=FLASK_PORT)



import json
from influxdb_client import Point

@APP.route('/publish', methods=['POST'])
def publish_to_influx():
    global INFLUX_WRITE_API, INFLUX_BUCKET, INFLUX_ORG
    try:
        print("uslo u publish to influx")

        # Parse incoming JSON payload
        data = request.json
        if not data:
            return jsonify({"status": "error", "message": "No JSON payload received"}), 400

        # Extract topic and value
        topic = data.get("topic")
        value = data.get("value")

        if not topic or not value:
            return jsonify({"status": "error", "message": "Missing 'topic' or 'value' in payload"}), 400

        # Parse value as JSON
        try:
            value = json.loads(value)  # Pretvori JSON string u Python dict
        except json.JSONDecodeError as e:
            print(f"Error decoding JSON: {e}")
            return jsonify({"status": "error", "message": "Invalid JSON format in 'value'"}), 400

        if not isinstance(value, dict):
            return jsonify({"status": "error", "message": "Expected 'value' to be a JSON object"}), 400

        # Create InfluxDB Point
        point = Point("sensor_data").tag("topic", topic)

        # Add each key-value pair as a field
        for key, val in value.items():
            if isinstance(val, (int, float, str, bool)):  # Only add supported types
                point = point.field(key, val)
            else:
                print(f"Skipping unsupported field: {key} = {val} (type: {type(val)})")

        # Write to InfluxDB
        INFLUX_WRITE_API.write(bucket=INFLUX_BUCKET, org=INFLUX_ORG, record=point)

        return jsonify({"status": "success", "message": "Data written to InfluxDB"}), 200

    except Exception as e:
        import traceback
        print("Error occurred while writing to InfluxDB:")
        traceback.print_exc()
        return jsonify({"status": "error", "message": str(e)}), 500



def create_influxdb_bucket(retention_policy="30d"):
    global INFLUX_CLIENT, INFLUX_BUCKET, INFLUX_ORG
    try:
        buckets_api = INFLUX_CLIENT.buckets_api()

        # Provera da li bucket već postoji
        existing_bucket = [b for b in buckets_api.find_buckets().buckets if b.name == INFLUX_BUCKET]
        if existing_bucket:
            print(f"Bucket '{INFLUX_BUCKET}' already exists.")
            return

        # Kreiranje bucket-a
        retention_rules = [{"type": "expire", "everySeconds": int(retention_policy[:-1]) * 24 * 60 * 60}]
        buckets_api.create_bucket(bucket_name=INFLUX_BUCKET, org=INFLUX_ORG, retention_rules=retention_rules)

        print(f"Bucket '{INFLUX_BUCKET}' created successfully!")
    except Exception as e:
        print(f"Error creating bucket: {e}")


# grafana credentials (username, password): admin, admin
# DUSAN TOKEN -> 9SNIy2GXj55k9HVnsuiwm1I3sYxULokEG0OkZwOx6QE1qXsxTwHkTYX4YI3-IXlTTtgI8JBUeTiM-x6USfeyyg==
# NATASA TOKEN -> cGiUjLiBHYb91wuA8yxn_aQzcwYNT4UrzRu41K3XC-Ut9a4K4KY3VFeLSgBvJ6uHcZTcqQn9xJH71VBUFDoayA==
if __name__ == "__main__":
    settings = load_settings()
    initialize_server(settings.get('INFLUXDB', {}), settings['FLASK_PORT'])
