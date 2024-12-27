from flask import Flask, request, jsonify
from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.write_api import SYNCHRONOUS

INFLUX_CLIENT = None
INFLUX_WRITE_API = None
APP = None

INFLUX_BUCKET = None
INFLUX_URL = None
INFLUX_TOKEN = None
INFLUX_ORG = None


def initialize_server(settings):
    INFLUX_URL = settings['URL']
    INFLUX_TOKEN = settings['TOKEN']
    INFLUX_ORG = settings['ORG']
    INFLUX_BUCKET = settings['BUCKET']

    APP = Flask(__name__)
    CLIENT = InfluxDBClient(url=INFLUX_URL, token=INFLUX_TOKEN, org=INFLUX_ORG)
    INFLUX_WRITE_API = CLIENT.write_api(write_options=SYNCHRONOUS)

@app.route('/publish', methods = ['POST'])
def publish_to_influx():
    try:
        data = request.json 
        topic = data.get("topic")
        value = data.get("value")
        #NOTE: PROBABLY WILL NEED TO SPLIT VALUE TO DIFFERENT COLUMNS IN INFLUX DB

        point = Point("sensor_data").tag("topic", topic).field("value", value)
        INFLUX_WRITE_API.write(bucket=INFLUX_BUCKET, org=INFLUX_ORG, record=point)

        return jsonify({"status": "success", "message": "Data written to InfluxDB"}), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500