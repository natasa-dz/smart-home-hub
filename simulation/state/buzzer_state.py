
buzzer_mode = "random"  # "random" or "manual"
alarm_active = False     # Used only in "manual" mode

def set_buzzer_mode(mode: str):
    global buzzer_mode
    buzzer_mode = mode

def set_alarm_active(state: bool):
    global alarm_active
    alarm_active = state

def get_buzzer_mode():
    return buzzer_mode

def is_alarm_active():
    return alarm_active

