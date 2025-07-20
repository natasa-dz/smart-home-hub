import { Component } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { HttpClient } from '@angular/common/http';
import { CommonModule } from '@angular/common';
@Component({
  selector: 'app-led-control',
  imports: [CommonModule, FormsModule],
  templateUrl: './led-control.html',
  styleUrl: './led-control.css',
  standalone: true
})

export class LedControl {
  isOn = false;
  selectedColor = '#ffffff';

  constructor(private http: HttpClient) {}

  sendCommand() {
    const [r, g, b] = this.hexToRgb(this.selectedColor);

    const payload = {
      state: this.isOn ? 'ON' : 'OFF',
      color: { r, g, b }
    };

    this.http.post('http://localhost:5000/rgb-control', payload).subscribe({
      next: () => console.log('✅ LED command sent'),
      error: () => console.error('❌ Failed to send LED command')
    });
  }

  private hexToRgb(hex: string): [number, number, number] {
    const cleanHex = hex.replace('#', '');
    const bigint = parseInt(cleanHex, 16);
    const r = (bigint >> 16) & 255;
    const g = (bigint >> 8) & 255;
    const b = bigint & 255;
    return [r, g, b];
  }
}
