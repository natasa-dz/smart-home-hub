import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import {HttpClient} from '@angular/common/http';

@Component({
  selector: 'app-simulations',
  standalone: true,
  templateUrl: './simulation.html',
  styleUrls: ['./simulation.css'],
  imports: [CommonModule, FormsModule],
})
export class SimulationComponent {
  selectedRoom = '';
  selectedComponent = '';
  rooms = ['PI 1', 'PI 2', 'PI 3'];

  componentsByRoom: Record<string, string[]> = {
    'PI 1': ['DMS', 'DL', 'DB', 'DUS1', 'RPIR1', 'RPIR2', 'DPIR1', 'DS1', 'RDHT1', 'RDHT2'],
    'PI 2': ['DS2', 'DUS2', 'DPIR2', 'GDHT', 'GLCD', 'GSG', 'RPIR3', 'RDHT3'],
    'PI 3': ['RPIR4', 'RDHT4', 'BB', 'B4SD', 'BIR', 'BRGB']
  };

  constructor(private http: HttpClient) {}
  get componentsForRoom(): string[] {
    return this.selectedRoom ? this.componentsByRoom[this.selectedRoom] : [];
  }

  startSimulation() {
    if (!this.selectedRoom || !this.selectedComponent) return;

    this.http.post('http://localhost:5000/start-simulation', {
      room: this.selectedRoom,
      component: this.selectedComponent
    }).subscribe({
      next: res => alert('Simulation started! ✅'),
      error: err => alert('Failed to start simulation ❌')
    });
  }

  simulateAll() {
    console.log(`🌐 Simulating all components in ${this.selectedRoom}`);

    const payload = {
      room: "ALL",
      component: "ALL"
    };

    this.http.post('http://localhost:5000/start-simulation', payload).subscribe({
      next: (response: any) => {
        console.log('✅ All components simulation started:', response);
        alert(response.message || 'Simulation started for all components.');
      },
      error: (error) => {
        console.error('❌ Failed to start simulation:', error);
        alert(error.error?.message || 'Failed to start simulation.');
      }
    });
  }

}
