import { ComponentFixture, TestBed } from '@angular/core/testing';

import { AlarmClock } from './alarm-clock';

describe('AlarmClock', () => {
  let component: AlarmClock;
  let fixture: ComponentFixture<AlarmClock>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [AlarmClock]
    })
    .compileComponents();

    fixture = TestBed.createComponent(AlarmClock);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
