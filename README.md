# 🏠 IoT Smart Home Simulation

## 📌 Overview
This project is a **Smart Home IoT simulation system** developed as part of an **Internet of Things** course.  
The system simulates multiple sensors and actuators inside a house, processes their data in real time, and visualizes results using **Grafana**.  
All devices are fully simulated in software, following realistic IoT communication and data-processing principles.

---

## 🔌 Simulated Devices

Sensors are organized across **three virtual Raspberry Pi units**:

### 🟦 PI 1 – Door & Security
- Keypad (PIN entry)  
- Door button  
- Ultrasonic distance sensor  
- PIR motion sensors  
- Buzzer  
- LED light  
- Temperature & humidity sensors  

### 🟩 PI 2 – Garage & Safe
- Ultrasonic sensor  
- Motion sensor  
- DHT sensor  
- LCD display  
- Gyroscope (gun safe)  

### 🟨 PI 3 – Bedroom
- PIR sensor  
- DHT sensor  
- Buzzer  
- 4-digit 7-segment display  
- Infrared sensor  
- RGB LED  

All devices are simulated using **threaded loops with configurable delays**.

---

## ⚙️ Core Features
- MQTT-based communication  
- Batch data publishing  
- Alarm system with PIN control  
- Motion detection and people counting  
- Alarm clock integration  
- Manual and automatic device control  
- Time-series data storage  
- Real-time data visualization  

---

## 🧠 Backend & Data Handling
- **Flask API** for data ingestion and control  
- **InfluxDB** for time-series storage  
- **Grafana** for live dashboards  

---

## ▶️ How to Run

1. Start **MQTT broker**, **InfluxDB**, and **Grafana**  
2. Configure `settings.json`  
3. Run backend:
   ```bash
   python server.py
   ```
4. Start simulations via terminal menu or API

5. Open Grafana at:
```bash
http://localhost:3000/
```
## 🧰 Technologies Used

- Python  
- MQTT (Mosquitto)  
- Flask  
- InfluxDB  
- Grafana  
- Multithreading  
- REST APIs
