import pytest
from tracker.fake_tracker import FakeTracker
from tracker.fake_serial import FakeSerial

@pytest.fixture
def tracker():
    return FakeTracker()

@pytest.fixture
def ser(tracker):
    s = FakeSerial(tracker)
    yield s          # ← the test runs here
    s.close()        # ← runs AFTER the test, even if the test FAILED

def test_write_returns_byte_count(ser):
    assert ser.write(b"GET VERSION\n") == 12
    
def test_reply_after_full_command(ser):
    ser.write(b"GET VERSION\n")
    assert ser.readline() == b"VERSION 1.0.0\r\n"
    
def test_write_rejects_text(ser):
    with pytest.raises (TypeError , match ="bytes"):
        assert ser.write("GET VERSION\n") 
        
def test_close_sets_is_open_false(ser):
    ser.close()
    assert not ser.is_open
    
def test_set_interval_out_of_range_raises(tracker):
    with pytest.raises (ValueError , match = "out of range"):
         tracker.set_interval(5)
    
    