class MockGPIO:
    BCM = "BCM"
    OUT = "OUT"
    IN = "IN"
    HIGH = "HIGH"
    LOW = "LOW"

    def __init__(self):
        self.pins = {}

    def setmode(self, mode):
        print(f"[MockGPIO] GPIO mode set to {mode}")

    def setup(self, pin, mode):
        self.pins[pin] = mode
        print(f"[MockGPIO] Pin {pin} set up as {mode}")

    def output(self, pin, state):
        if pin not in self.pins or self.pins[pin] != MockGPIO.OUT:
            raise RuntimeError(f"[MockGPIO] Pin {pin} not set as OUT")
        print(f"[MockGPIO] Pin {pin} set to {state}")

    def input(self, pin):
        if pin not in self.pins or self.pins[pin] != MockGPIO.IN:
            raise RuntimeError(f"[MockGPIO] Pin {pin} not set as IN")
        print(f"[MockGPIO] Reading state from pin {pin}")
        return MockGPIO.LOW  # Mock behavior

    def cleanup(self):
        self.pins.clear()
        print("[MockGPIO] GPIO cleanup called")

GPIO = MockGPIO()
