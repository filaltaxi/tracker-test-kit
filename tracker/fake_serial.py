class FakeSerial:
    def __init__(self, tracker):
        self.tracker = tracker
        self._incoming = bytearray()
        self._outgoing = bytearray()
        self.is_open = True
        self.timeout = 0.5

    def write(self, data):
        if not isinstance(data, (bytes, bytearray)):
            raise TypeError("write needs bytes, not str")
        self._incoming += data
        while b"\n" in self._incoming:
            i = self._incoming.find(b"\n")
            line = bytes(self._incoming[:i + 1])
            del self._incoming[:i + 1]
            text = line.decode().strip()
            reply = self.tracker.handle(text)
            self._outgoing += (reply + "\r\n").encode()
        return len(data)

    def readline(self):
        if len(self._outgoing) == 0:
            return b""
        i = self._outgoing.find(b"\n")
        if i == -1:
            line = bytes(self._outgoing)
            self._outgoing.clear()
            return line
        line = bytes(self._outgoing[:i + 1])
        del self._outgoing[:i + 1]
        return line

    @property
    def in_waiting(self):
        return len(self._outgoing)

    def reset_input_buffer(self):
        self._outgoing.clear()

    def close(self):
        self.is_open = False