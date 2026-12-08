import pytest
from tracker.fake_tracker import FakeTracker
from tracker.fake_serial import FakeSerial
from tracker.client import TrackerClient

@pytest.fixture
def client(ser):
    return TrackerClient(ser)

@pytest.fixture
def ser(tracker):
    s = FakeSerial(tracker)
    yield s          # ← the test runs here
    s.close()        # ← runs AFTER the test, even if the test FAILED

@pytest.fixture
def tracker():
    return FakeTracker()

def test_get_version(client):
    assert client.get_version() == "1.0.0"
    
def test_get_interval_default(client):
    assert client.get_interval() == 30
    
def test_set_interval_then_get(client):
    assert client.set_interval(60) == "OK"
    assert client.get_interval() == 60
    