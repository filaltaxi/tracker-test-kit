from tracker.fake_tracker import FakeTracker
from tracker.fake_serial import FakeSerial
from tracker.client import TrackerClient

ser = FakeSerial(FakeTracker())
client = TrackerClient(ser)

assert client.ask("GET VERSION") == "VERSION 1.0.0"
assert client.get_version() == "1.0.0"
assert client.get_interval() == 30
assert client.set_interval(60) == "OK"
assert client.get_interval() == 60
assert client.set_interval(5) == "ERROR OUT OF RANGE"
assert client.get_interval() == 60
assert client.ask("REBOOT") == "ERROR UNKNOWN COMMAND"

try:
    ser.write("GET VERSION\n")
    assert False, "FakeSerial must reject str, like pyserial"
except TypeError:
    pass

ser.close()
assert not ser.is_open
print("all checks passed")