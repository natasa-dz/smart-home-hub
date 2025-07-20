import { Component } from '@angular/core';
import { SafePipe } from './safe.pipe';
import { NgIf, NgFor, AsyncPipe } from '@angular/common';
import { FormsModule } from '@angular/forms';

@Component({
  selector: 'app-component-status',
  standalone: true,
  imports: [NgIf, NgFor, FormsModule, SafePipe],
  templateUrl: './component-status.html',
  styleUrl: './component-status.css'
})
export class ComponentStatus {

  componentPanelMap: Record<string, number> = {
    'DL': 1,
    'DB': 2,
    'DMS': 3,
    'DUS1': 4,
    'RPIR1': 5,
    'RPIR2': 6,
    'DPIR1': 7,
    'DS1': 8,
    'RDHT1': 9,
    'RDHT2': 10,
    'DS2': 11,
    'DUS2': 12,
    'DPIR2': 13,
    'GDHT': 14,
    'GLCD': 15,
    'GSG': 16,
    'RPIR3': 17,
    'RDHT3': 18,
    'RPIR4': 19,
    'RDHT4': 20,
    'BB': 21,
    'B4SD': 22,
    'BIR': 23,
    'BRGB': 24
  };


  rooms: string[] = ['PI 1', 'PI 2', 'PI 3'];
  selectedRoom: string = '';
  selectedComponent: string = '';

  roomComponents: Record<string, string[]> = {
    'PI 1': ['DMS', 'DL', 'DB', 'DUS1', 'RPIR1', 'RPIR2', 'DPIR1', 'DS1', 'RDHT1', 'RDHT2'],
    'PI 2': ['DS2', 'DUS2', 'DPIR2', 'GDHT', 'GLCD', 'GSG', 'RPIR3', 'RDHT3'],
    'PI 3': ['RPIR4', 'RDHT4', 'BB', 'B4SD', 'BIR', 'BRGB']
  };

  get componentsForRoom(): string[] {
    return this.selectedRoom ? this.roomComponents[this.selectedRoom] : [];
  }

  get grafanaUrl(): string | null {
    if (!this.selectedComponent || !this.componentPanelMap[this.selectedComponent]) {
      return null;
    }

    const panelId = this.componentPanelMap[this.selectedComponent];
    const baseUrl = 'http://localhost:3000/d-solo/bes3hzrbrmvi8a/dl-dashboard';
    const from = 'now-30m';
    const to = 'now';

    return `${baseUrl}?orgId=1&from=${from}&to=${to}&timezone=browser&refresh=5s&panelId=${panelId}&__feature.dashboardSceneSolo`;
  }

}
