from collections import deque
import time

class DistanceBuffer:
    def __init__(self, window=5):
        self.buffer = deque(maxlen=100)
        self.window = window

    def add(self, value):
        self.buffer.append((time.time(), value))

    def get_recent(self):
        now = time.time()
        return [v for t, v in self.buffer if now - t <= self.window]
