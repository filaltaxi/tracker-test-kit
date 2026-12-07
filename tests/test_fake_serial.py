import pytest
from tracker.fake_tracker import FakeTracker
from tracker.fake_serial import FakeSerial


def test_write_returns_byte_count():
    ser = FakeSerial(FakeTracker())
    assert ser.write(b"GET VERSION\n") == 12
    
def test_reply_after_full_command():
    ser = FakeSerial(FakeTracker())
    ser.write(b"GET VERSION\n")
    assert ser.readline() == b"VERSION 1.0.0\r\n"
    
def test_write_rejects_text():
    ser = FakeSerial(FakeTracker())
    with pytest.raises (TypeError , match ="bytes"):
        assert ser.write("GET VERSION\n") 
        
def test_close_sets_is_open_false():
    ser = FakeSerial(FakeTracker())
    ser.close()
    assert not ser.is_open
    
def test_set_interval_out_of_range_raises():
    t = FakeTracker()
    with pytest.raises (ValueError , match = "out of range"):
         t.set_interval(5)
    
    