from tracker.fake_tracker import FakeTracker
from tracker.fake_serial import FakeSerial

ser = FakeSerial(FakeTracker())
assert ser.is_open

assert ser.write(b"GET VERSION\n") == 12
assert ser.in_waiting == 15
assert ser.readline() == b"VERSION 1.0.0\r\n"
assert ser.readline() == b""

ser.write(b"GET VERSION\nREBOOT\n")
assert ser.readline() == b"VERSION 1.0.0\r\n"
assert ser.readline() == b"ERROR UNKNOWN COMMAND\r\n"

ser.write(b"GET VERSION\n")
ser.reset_input_buffer()
assert ser.in_waiting == 0

try:
    ser.write("GET VERSION\n")
    assert False, "should have raised TypeError"
except TypeError:
    pass

ser.close()
assert not ser.is_open
print("all checks passed")