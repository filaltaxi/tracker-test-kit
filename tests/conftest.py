import pytest
from tracker.fake_tracker import FakeTracker
from tracker.fake_serial import FakeSerial
from tracker.client import TrackerClient


@pytest.fixture
def tracker():
    return FakeTracker()


@pytest.fixture
def ser(tracker):
    s = FakeSerial(tracker)
    yield s
    s.close()


@pytest.fixture
def client(ser):
    return TrackerClient(ser)