class TrackerClient:
    def __init__(self, ser):
        self.ser = ser

    def send(self, command, eol="\n"):
        line = command + eol
        data = line.encode()
        self.ser.write(data)

    def read_reply(self):
        while True:
            value = self.ser.readline()
            if value == b"":
                return None
            try:
                text = value.decode()
            except UnicodeDecodeError:
                raise ValueError(f"garbage bytes: {value.hex()}")
            text = text.strip()
            if text != "":
                return text

    def ask(self, command):
        self.ser.reset_input_buffer()
        self.send(command)
        text = self.read_reply()
        if text is None:
            raise TimeoutError(f"no reply to {command} within {self.ser.timeout} s")
        return text

    def get_version(self):
        reply = self.ask("GET VERSION")
        return reply[8:]

    def get_interval(self):
        reply = self.ask("GET INTERVAL")
        return int(reply[9:])

    def set_interval(self, seconds):
        return self.ask(f"SET INTERVAL {seconds}")