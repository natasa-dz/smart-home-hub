alarm_time = None
alarm_active = False

def set_alarm_time(time_str: str):
    global alarm_time
    alarm_time = time_str

def get_alarm_time():
    return alarm_time

def set_alarm_active(state: bool):
    global alarm_active
    alarm_active = state

def is_alarm_active():
    return alarm_active
