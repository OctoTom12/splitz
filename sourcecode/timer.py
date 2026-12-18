import time

class Timer:
    def __init__(self):
        self.start_time = time.perf_counter()
        print(self.start_time)

    def update(self):
        self.elapsed_time = time.perf_counter() - self.start_time
        