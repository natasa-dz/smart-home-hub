led_mode = "auto"
led_triggered = False

def set_led_mode(mode: str):
    global led_mode
    led_mode = mode

def get_led_mode():
    return led_mode

def set_led_triggered(state: bool):
    global led_triggered
    led_triggered = state

def is_led_triggered():
    return led_triggered
