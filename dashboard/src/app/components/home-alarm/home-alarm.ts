import { Component } from '@angular/core';
import {CommonModule} from '@angular/common';
import {FormsModule} from '@angular/forms';
import {HttpClient} from '@angular/common/http';
@Component({
  selector: 'app-home-alarm',
  imports: [CommonModule, FormsModule],
  templateUrl: './home-alarm.html',
  styleUrl: './home-alarm.css',
  standalone: true
})
export class HomeAlarm {

  pin = '';
  message = '';
  alarmActive = false;
  alarmTriggered = false;

  constructor(private http: HttpClient) {
    this.pollAlarmStatus();
  }

  submitPin() {
    this.http.post<any>('http://localhost:5000/enter-pin', { pin: this.pin }, {
      headers: { 'Content-Type': 'application/json' }
    }).subscribe(res => {
        this.message = res.alarm_status === "ALARM_ARMED"
          ? "✅ Alarm ON."
          : "🛑 Alarm OFF.";
        this.pin = '';
        this.checkAlarmStatus();
      }, err => {
        this.message = "❌ ERROR! Enter PIN again.";
      });
  }

  checkAlarmStatus() {
    this.http.get<any>('http://localhost:5000/alarm-status')
      .subscribe(res => {
        this.alarmActive = res.active;
        this.alarmTriggered = res.triggered;
      });
  }

  pollAlarmStatus() {
    setInterval(() => this.checkAlarmStatus(), 5000); // every 5s
  }

}
