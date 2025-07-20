import { ComponentFixture, TestBed } from '@angular/core/testing';

import { HomeAlarm } from './home-alarm';

describe('HomeAlarm', () => {
  let component: HomeAlarm;
  let fixture: ComponentFixture<HomeAlarm>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [HomeAlarm]
    })
    .compileComponents();

    fixture = TestBed.createComponent(HomeAlarm);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
