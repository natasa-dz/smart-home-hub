import {Component, NgModule} from '@angular/core';
import {CommonModule} from '@angular/common';
import {FormsModule} from '@angular/forms';
import { HttpClient } from '@angular/common/http';


@Component({
  selector: 'app-alarm-clock',
  standalone: true,
  templateUrl: './alarm-clock.html',
  styleUrls: ['./alarm-clock.css'],
  imports: [CommonModule, FormsModule]
})


export class AlarmClock {
  alarmTime: string = '';
  alarmActive: boolean = false;
  lastSetTime: string | null = null;

  constructor(private http: HttpClient) {}

  setAlarm() {
    if (!this.alarmTime) return;

    this.http.post('http://localhost:5000/set-alarm', {
      time: this.alarmTime
    }).subscribe({
      next: (res: any) => {
        this.alarmActive = true;
        this.lastSetTime = this.alarmTime;
        console.log(`⏰ Alarm set for ${this.alarmTime}`);
        alert(res.message);
      },
      error: err => {
        console.error('❌ Error setting alarm:', err);
        alert('Failed to set alarm');
      }
    });
  }


  stopAlarm() {
    this.http.post('http://localhost:5000/stop-alarm', {}).subscribe({
      next: (res: any) => {
        this.alarmActive = false;
        console.log('🛑 Alarm stopped');
        alert(res.message);
      },
      error: err => {
        console.error('❌ Error stopping alarm:', err);
        alert('Failed to stop alarm');
      }
    });
  }

}
