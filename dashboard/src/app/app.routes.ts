import { Routes } from '@angular/router';
import { SimulationComponent } from './components/simulation/simulation';
import { AlarmClock } from './components/alarm-clock/alarm-clock';
import { ComponentStatus } from './components/component-status/component-status';
import {HomeAlarm} from './components/home-alarm/home-alarm';
import {LedControl} from './components/led-control/led-control';

export const  routes: Routes = [
  { path: '', redirectTo: 'simulation', pathMatch: 'full' },
  { path: 'simulation', component: SimulationComponent },
  { path: 'alarm-clock', component: AlarmClock },
  { path: 'component-status', component: ComponentStatus },
  { path: 'home-alarm', component: HomeAlarm },
  { path: 'led-control', component: LedControl }
];
