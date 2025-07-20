import { ComponentFixture, TestBed } from '@angular/core/testing';

import { ComponentStatus } from './component-status';

describe('ComponentStatus', () => {
  let component: ComponentStatus;
  let fixture: ComponentFixture<ComponentStatus>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [ComponentStatus]
    })
    .compileComponents();

    fixture = TestBed.createComponent(ComponentStatus);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
