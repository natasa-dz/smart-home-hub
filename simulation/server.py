from flask import Flask, request, jsonify
from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.write_api import SYNCHRONOUS
from settings import load_settings
import json
from simulation_globals import (
    settings, mqtt_client, threads, stop_event,
    alarm_manager, motion_handler, environment_handler, daemon)
from influxdb_client import Point
from simulation_runner import handle_option, simulate_all
from flask_cors import CORS
from state.alarm_clock_state import set_alarm_time
from coordinator.alarm_clock import AlarmClockManager
from simulation_globals import alarm_manager
import time
from state.rgb_led_state import led_state
from components.rgb_led import rgb_led_callback
INFLUX_CLIENT = None
INFLUX_WRITE_API = None
APP = Flask(__name__)
CORS(APP)

INFLUX_BUCKET = None
INFLUX_URL = None
INFLUX_TOKEN = None
INFLUX_ORG = None

alarm_clock_manager = AlarmClockManager()


def initialize_server(settings, FLASK_PORT):
    global INFLUX_CLIENT, INFLUX_WRITE_API, INFLUX_BUCKET, INFLUX_URL, INFLUX_TOKEN, INFLUX_ORG

    INFLUX_URL = settings['URL']
    INFLUX_TOKEN = settings['TOKEN']
    INFLUX_ORG = settings['ORG']
    INFLUX_BUCKET = settings['BUCKET']
    INFLUX_CLIENT = InfluxDBClient(url=INFLUX_URL, token=INFLUX_TOKEN, org=INFLUX_ORG, timeout=60000)

    create_influxdb_bucket()

    INFLUX_WRITE_API = INFLUX_CLIENT.write_api(write_options=SYNCHRONOUS)
    APP.run(debug=True, host="0.0.0.0", port=FLASK_PORT)

@APP.route('/publish', methods=['POST'])
def publish_to_influx():
    global INFLUX_WRITE_API, INFLUX_BUCKET, INFLUX_ORG
    try:
        print("uslo u publish to influx")

        data = request.json
        if not data:
            return jsonify({"status": "error", "message": "No JSON payload received"}), 400

        topic = data.get("topic")
        value = data.get("value")

        if not topic or not value:
            return jsonify({"status": "error", "message": "Missing 'topic' or 'value' in payload"}), 400

        try:
            value = json.loads(value)
        except json.JSONDecodeError as e:
            print(f"Error decoding JSON: {e}")
            return jsonify({"status": "error", "message": "Invalid JSON format in 'value'"}), 400

        if not isinstance(value, dict):
            return jsonify({"status": "error", "message": "Expected 'value' to be a JSON object"}), 400

        point = Point("sensor_data").tag("topic", topic)

        for key, val in value.items():
            if isinstance(val, (int, float, str, bool)):
                point = point.field(key, val)
            else:
                print(f"Skipping unsupported field: {key} = {val} (type: {type(val)})")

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


@APP.route("/start-simulation", methods=["POST"])
def start_simulation():
    data = request.json

    room = data.get("room")
    component = data.get("component")

    if room == "ALL" or component == "ALL":
        simulate_all(
            daemon,
            mqtt_client,
            settings,
            threads,
            stop_event,
            alarm_manager,
            motion_handler,
            environment_handler
        )
        return jsonify({"status": "success", "message": "Simulation for all components started."}), 200

    if not room or not component:
        return jsonify({"status": "error", "message": "Missing room or component"}), 400

    option_map = {
        "PI 1": {
            "DMS": "1", "DL": "2", "DB": "3", "DUS1": "4", "RPIR1": "5", "RPIR2": "6",
            "DPIR1": "7", "DS1": "8", "RDHT1": "9", "RDHT2": "10"
        },
        "PI 2": {
            "DS2": "11", "DUS2": "12", "DPIR2": "13", "GDHT": "14", "GLCD": "15", "GSG": "16",
            "RPIR3": "17", "RDHT3": "18"
        },
        "PI 3": {
            "RPIR4": "19", "RDHT4": "20", "BB": "21", "B4SD": "22", "BIR": "23", "BRGB": "24"
        }
    }

    try:
        option = option_map[room][component]
        handle_option(daemon, option, settings, threads, stop_event, mqtt_client, alarm_manager, motion_handler, environment_handler)
        return jsonify({"status": "success", "message": f"Simulation for {component} started."}), 200
    except KeyError:
        return jsonify({"status": "error", "message": "Invalid room/component"}), 400


@APP.route("/set-alarm", methods=["POST"])
def set_alarm():
    data = request.json
    time_str = data.get("time")  # format: "HH:MM"

    if not time_str:
        return jsonify({"status": "error", "message": "Missing time"}), 400

    try:
        set_alarm_time(time_str)
        alarm_clock_manager.reset_alarm_flag()
        alarm_clock_manager.start()  

        return jsonify({"status": "success", "message": f"Alarm set for {time_str}"}), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


@APP.route("/stop-alarm", methods=["POST"])
def stop_alarm():
    try:
        alarm_clock_manager.stop_alarm()
        return jsonify({"status": "success", "message": "Alarm stopped"}), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500



@APP.route("/enter-pin", methods = ["POST"])
def handle_pin():

    try:
        data = request.get_json(force=True)  # <-- force parsing JSON
        print("Received data:", data)        # Debug print

        pin = data.get('pin')
        if not pin:
            return jsonify({"status": "error", "message": "PIN not provided"}), 400

        alarm_manager.handle_pin_entry(pin)
        status = "ALARM_ARMED" if alarm_manager.alarm_active else "ALARM_DISARMED"

        return jsonify({"status": "success", "alarm_status": status}), 200

    except Exception as e:
        print("Error handling PIN:", e)
        return jsonify({"status": "error", "message": "Invalid request"}), 400
    
@APP.route('/alarm-status', methods=['GET'])
def alarm_status():
    print("Alarm active: ", alarm_manager.alarm_active)
    return jsonify({"active": alarm_manager.alarm_active, "triggered": alarm_manager.alarm_triggered})



@APP.route("/rgb-control", methods=["POST"])
def control_rgb_led():
    try:
        data = request.get_json()
        color = data.get("color")  # Expecting a dict with keys 'r', 'g', 'b'
        state = data.get("state")  # "ON" or "OFF"

        if color is None or state is None:
            return jsonify({"status": "error", "message": "Missing 'color' or 'state'"}), 400

        led_state["color"] = color if state.upper() == "ON" else {"r": 0, "g": 0, "b": 0}
        led_state["on"] = state.upper() == "ON"
        led_state["external_control"] = True

        timestamp = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime())
        print(f"🌐 BRGB LED manual control: {state}, color={color} at {timestamp}")

        rgb_led_callback(
            led_state["color"],
            mqtt_topic="BRGB",
            daemon=daemon,
            simulated=True,
            device_name="BRGB",
            pi=3
        )

        return jsonify({"status": "success", "message": "RGB LED updated"}), 200

    except Exception as e:
        print(f"❌ Error in RGB control: {e}")
        return jsonify({"status": "error", "message": str(e)}), 500


# grafana credentials (username, password): admin, admin
# DUSAN TOKEN -> 9SNIy2GXj55k9HVnsuiwm1I3sYxULokEG0OkZwOx6QE1qXsxTwHkTYX4YI3-IXlTTtgI8JBUeTiM-x6USfeyyg==
# NATASA TOKEN -> cGiUjLiBHYb91wuA8yxn_aQzcwYNT4UrzRu41K3XC-Ut9a4K4KY3VFeLSgBvJ6uHcZTcqQn9xJH71VBUFDoayA==

if __name__ == "__main__":
    settings = load_settings()
    initialize_server(settings.get('INFLUXDB', {}), settings['FLASK_PORT'])
