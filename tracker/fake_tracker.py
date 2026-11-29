class FakeTracker:
    def __init__(self):
        self.reset()

    def reset(self):
        self.version = "1.0.0"
        self.interval = 30

    def handle(self, command):
        parts = command.split()
        n = len(parts)
        if n == 0:
            return "ERROR UNKNOWN COMMAND"

        if parts[0] == "SET":
            if n <= 2:
                return "ERROR BAD VALUE"
            if parts[1] != "INTERVAL":
                return "ERROR UNKNOWN COMMAND"
            value = self.parse_interval(parts[2])
            if value is None:
                return "ERROR BAD VALUE"
            try:
                self.set_interval(value)
            except ValueError:
                return "ERROR OUT OF RANGE"
            return "OK"

        if parts[0] == "GET":
            if n <= 1:
                return "ERROR UNKNOWN COMMAND"
            if parts[1] == "VERSION":
                return f"VERSION {self.version}"
            if parts[1] == "INTERVAL":
                return f"INTERVAL {self.interval}"
            return "ERROR UNKNOWN COMMAND"

        return "ERROR UNKNOWN COMMAND"

    def parse_interval(self, text):
        try:
            return int(text)
        except ValueError:
            return None

    def set_interval(self, seconds):
        if not 10 <= seconds <= 3600:
            raise ValueError(f"interval out of range: {seconds}")
        self.interval = seconds